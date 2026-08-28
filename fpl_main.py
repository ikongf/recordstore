"""FPL Trend Radar — orchestration for Fantasy Premier League signals.

Flow: fetch PL FPL news -> extract term document-frequency counts ->
store today's counts -> compare to rolling baseline -> collect spikes ->
hand to LLM for semantic pattern synthesis -> write insight report.

Run manually: ./.venv/bin/python fpl_main.py
"""

from datetime import date
from pathlib import Path

from connectors.reddit import FPLNewsConnector
from detector.keyword_trend import extract_ngram_counts, detect_spikes
from storage import db
from reporter.report import generate_report_llm

REPORTS_DIR = Path(__file__).resolve().parent / "reports" / "fpl"

BASELINE_WINDOW_DAYS = 7  # Shorter window for FPL (more volatile)
MIN_HISTORY_DAYS = 2
MIN_COUNT = 2  # Lower threshold for news (noisier data)
MIN_RATIO = 2.5


def run():
    today = date.today().isoformat()
    conn = db.get_connection()

    all_spikes = []

    connector = FPLNewsConnector(label="premierleague.com")
    try:
        result = connector.fetch()
    except Exception as e:
        print(f"[error] failed to fetch FPL news: {e}")
        return []

    if not result.items:
        print(f"{result.source_name}: no items fetched")
        return []

    counts = extract_ngram_counts(result.items)
    db.upsert_counts(conn, today, result.source_name, counts)

    history_days = db.get_history_day_count(conn, result.source_name, today)
    print(f"{result.source_name}: {len(result.items)} articles, "
          f"{len(counts)} terms, {history_days} prior day(s) of history")

    if history_days < MIN_HISTORY_DAYS:
        print(f"  -> skipping spike detection (need {MIN_HISTORY_DAYS}+ days of history)")
        return []

    def lookup(term, _source=result.source_name):
        return db.get_baseline_avg(conn, _source, term, today, BASELINE_WINDOW_DAYS)

    spikes = detect_spikes(counts, lookup, min_count=MIN_COUNT, min_ratio=MIN_RATIO)
    for s in spikes:
        all_spikes.append(s._replace(source=result.source_name))

    print(f"\nTotal spikes detected: {len(all_spikes)}")
    for s in all_spikes[:10]:  # Show top 10
        print(f"  {s.term}: {s.today_count} mentions (baseline {s.baseline_avg:.1f}, {s.ratio:.1f}x)")

    if not all_spikes:
        print("No spikes -> skipping report generation.")
        return all_spikes

    # Use LLM to synthesize FPL-specific patterns
    try:
        report_text = generate_report_llm(
            all_spikes,
            domain="Fantasy Premier League",
            context="These are term mentions from PL FPL news that spiked today. "
                    "Interpret them as FPL strategy patterns, player rumors, team news, chip strategies, injury updates, etc. "
                    "Focus on actionable insights (who to transfer in/out, when to use chips, formation shifts, upcoming fixtures). "
                    "Only mention patterns that appear multiple times or across multiple contexts — ignore single-mention noise."
        )
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        out_path = REPORTS_DIR / f"{today}.txt"
        out_path.write_text(report_text, encoding="utf-8")
        print(f"\nFPL report written to {out_path}")
    except Exception as e:
        print(f"[warn] LLM report generation failed: {e}")

    return all_spikes


if __name__ == "__main__":
    run()
