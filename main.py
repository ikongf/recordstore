"""Trend Radar v0 orchestration.

Flow: fetch each connector -> extract term document-frequency counts ->
store today's counts -> compare to rolling baseline -> collect spikes
across all sources -> (later step) hand spikes to the LLM reporter.

Run manually: ./.venv/bin/python main.py
"""

from datetime import date
from pathlib import Path

from connectors.rss import RSSConnector
from detector.keyword_trend import extract_ngram_counts, detect_spikes
from storage import db

REPORTS_DIR = Path(__file__).resolve().parent / "reports"

BASELINE_WINDOW_DAYS = 14
MIN_HISTORY_DAYS = 3  # don't trust spike ratios until we have at least this many prior days
MIN_COUNT = 3
MIN_RATIO = 3.0

FEEDS = [
    ("https://www.allure.com/feed/rss", "allure"),
    ("https://www.refinery29.com/en-us/rss.xml", "refinery29"),
    ("https://www.harpersbazaar.com/rss/all.xml/", "harpersbazaar"),
]


def run():
    today = date.today().isoformat()
    conn = db.get_connection()

    all_spikes = []

    for url, label in FEEDS:
        connector = RSSConnector(url, label)
        try:
            result = connector.fetch()
        except Exception as e:
            print(f"[warn] failed to fetch {label}: {e}")
            continue

        counts = extract_ngram_counts(result.items)
        db.upsert_counts(conn, today, result.source_name, counts)

        history_days = db.get_history_day_count(conn, result.source_name, today)
        print(f"{result.source_name}: {len(result.items)} items, "
              f"{len(counts)} terms, {history_days} prior day(s) of history")

        if history_days < MIN_HISTORY_DAYS:
            print(f"  -> skipping spike detection (need {MIN_HISTORY_DAYS}+ days of history)")
            continue

        def lookup(term, _source=result.source_name):
            return db.get_baseline_avg(conn, _source, term, today, BASELINE_WINDOW_DAYS)

        spikes = detect_spikes(counts, lookup, min_count=MIN_COUNT, min_ratio=MIN_RATIO)
        for s in spikes:
            all_spikes.append(s._replace(source=result.source_name))

    print(f"\nTotal spikes detected across all sources: {len(all_spikes)}")
    for s in all_spikes:
        print(f"  {s.source}: '{s.term}' today={s.today_count} "
              f"baseline={s.baseline_avg:.1f} ratio={s.ratio:.1f}x")

    if not all_spikes:
        print("No spikes -> skipping report generation (nothing to report).")
        return all_spikes

    from reporter.report import generate_report

    report_text = generate_report(all_spikes)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REPORTS_DIR / f"{today}.txt"
    out_path.write_text(report_text, encoding="utf-8")
    print(f"\nReport written to {out_path}")

    return all_spikes


if __name__ == "__main__":
    run()
