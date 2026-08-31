"""Collect a small data-center monitor cache and write a reviewable digest.

Run with: ./.venv/bin/python data_center_monitor.py
"""

import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "monitor" / "data-centers"
REPORT_DIR = ROOT / "reports" / "monitor"
PRODUCT_HUNT_DIR = ROOT / "data" / "producthunt"
USER_AGENT = "Mozilla/5.0 (trend-radar personal research script)"

SOURCES = (
    ("Data Center Dynamics", "industry", "https://www.datacenterdynamics.com/en/rss/"),
    ("EIA Today in Energy", "official-energy", "https://www.eia.gov/rss/todayinenergy.xml"),
    ("Utility Dive", "energy-industry", "https://www.utilitydive.com/feeds/news/"),
)

DIRECT_TERMS = ("data center", "datacentre", "hyperscale", "colocation", "colocation", "cloud region")
CONTEXT_TERMS = (
    "grid", "electricity", "power", "transmission", "interconnection", "utility",
    "cooling", "water", "ai", "gpu", "energy demand", "natural gas",
)
CONCRETE_TERMS = (
    "approve", "build", "construction", "contract", "deal", "expand", "launch",
    "outage", "permit", "plan", "project", "regulation", "rule", "supply",
)
TAG_TERMS = {
    "AI capacity": (" ai", "gpu", "cloud"),
    "grid": ("grid", "electricity", "power", "transmission", "interconnection", "utility"),
    "water": ("water", "cooling"),
    "construction": ("build", "construction", "permit", "project", "expand"),
    "regulation": ("regulation", "rule", "policy", "permit"),
}
TAG_RE = re.compile(r"<[^>]+>")


def clean_text(value: str | None) -> str:
    return " ".join(unescape(TAG_RE.sub(" ", value or "")).split())


def parse_date(value: str | None) -> str | None:
    if not value:
        return None
    try:
        return parsedate_to_datetime(value).astimezone(UTC).isoformat()
    except (TypeError, ValueError):
        return value.strip()


def fetch_rss(name: str, source_type: str, url: str) -> list[dict]:
    response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=15)
    response.raise_for_status()
    root = ET.fromstring(response.content)
    items = []
    for item in root.iter("item"):
        title = clean_text(item.findtext("title"))
        summary = clean_text(item.findtext("description"))
        if not title:
            continue
        items.append({
            "source": name,
            "source_type": source_type,
            "title": title,
            "summary": summary,
            "url": clean_text(item.findtext("link")),
            "published_at": parse_date(item.findtext("pubDate")),
        })
    return items


def score_item(item: dict) -> tuple[str, list[str], int]:
    text = f"{item['title']} {item['summary']}".lower()
    direct = sum(term in text for term in DIRECT_TERMS)
    context = sum(term in text for term in CONTEXT_TERMS)
    concrete = sum(term in text for term in CONCRETE_TERMS)
    tags = [tag for tag, terms in TAG_TERMS.items() if any(term in text for term in terms)]
    score = direct * 2 + min(context, 2) + min(concrete, 1)
    if direct and (context or concrete):
        outcome = "important"
    elif context and concrete:
        outcome = "watch"
    else:
        outcome = "noise"
    return outcome, tags, score


def product_hunt_summary() -> tuple[int, list[str]]:
    snapshots = sorted(PRODUCT_HUNT_DIR.glob("*.json"))
    products = []
    for snapshot in snapshots:
        products.extend(json.loads(snapshot.read_text(encoding="utf-8")))
    agent_count = sum("agent" in f"{p['name']} {p['tagline']}".lower() for p in products)
    ai_count = sum("ai" in f"{p['name']} {p['tagline']}".lower() for p in products)
    observations = [
        f"{len(snapshots)} daily snapshots contain {len(products)} launches.",
        f"{agent_count} launches mention 'agent'; {ai_count} mention 'AI'.",
        "This is useful category context, but three daily launch lists are not enough to call a trend.",
    ]
    return len(snapshots), observations


def write_digest(snapshot_date: str, items: list[dict]) -> Path:
    classified = []
    for item in items:
        outcome, tags, score = score_item(item)
        classified.append({**item, "outcome": outcome, "tags": tags, "score": score})
    important = sorted(
        (item for item in classified if item["outcome"] == "important"),
        key=lambda item: item["score"], reverse=True,
    )
    watch = sorted(
        (item for item in classified if item["outcome"] == "watch"),
        key=lambda item: item["score"], reverse=True,
    )
    _, product_hunt_notes = product_hunt_summary()
    lines = [
        "# Monitor Experiment Digest",
        f"**Date:** {snapshot_date}",
        "**Topic:** Data centers",
        "**Status:** First cache-and-digest experiment; classifications are transparent rules, not LLM judgments.",
        "",
        "## What Was Collected",
        f"{len(items)} RSS items from Data Center Dynamics, EIA Today in Energy, and Utility Dive were saved to the local raw cache.",
        "",
        "## Interesting Information",
    ]
    if important:
        for item in important[:7]:
            tags = ", ".join(item["tags"]) or "direct industry coverage"
            lines.extend([
                f"### {item['title']}",
                f"**Source:** {item['source']} | **Tags:** {tags}",
                f"**Why surfaced:** Direct data-center coverage with a concrete development signal.",
                item["summary"] or "No RSS summary supplied.",
                item["url"],
                "",
            ])
    else:
        lines.extend(["No items met the first strict `important` rule.", ""])
    lines.extend(["## Watch List"])
    if watch:
        for item in watch[:5]:
            tags = ", ".join(item["tags"]) or "energy context"
            lines.extend([
                f"- **{item['title']}** ({item['source']}; {tags}): adjacent energy or infrastructure development worth retaining, but no explicit data-center connection.",
            ])
    else:
        lines.append("No adjacent items met the `watch` rule.")
    lines.extend([
        "",
        "## Product Hunt Cache Check",
        *[f"- {note}" for note in product_hunt_notes],
        "",
        "## Experiment Readout",
        "The cache proves that source items can be retained with provenance before filtering. The next question is qualitative: do the surfaced items feel genuinely useful, and do the rule outcomes match that judgment? Revise the topic profile and rules before adding an LLM pass.",
        "",
    ])
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = REPORT_DIR / f"{snapshot_date}-data-center-digest.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def run() -> None:
    fetched_at = datetime.now(UTC)
    items = []
    for name, source_type, url in SOURCES:
        items.extend(fetch_rss(name, source_type, url))
    snapshot_date = fetched_at.date().isoformat()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = DATA_DIR / f"{snapshot_date}.json"
    cache_path.write_text(json.dumps({"fetched_at": fetched_at.isoformat(), "items": items}, indent=2) + "\n", encoding="utf-8")
    report_path = write_digest(snapshot_date, items)
    print(f"Saved {len(items)} raw items to {cache_path}")
    print(f"Saved digest to {report_path}")


if __name__ == "__main__":
    run()