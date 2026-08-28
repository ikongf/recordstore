"""Fetch and save one Product Hunt raw-data snapshot manually.

Run with: ./.venv/bin/python producthunt_main.py
"""

import json
from pathlib import Path

from connectors.producthunt import ProductHuntConnector

DATA_DIR = Path(__file__).resolve().parent / "data" / "producthunt"


def run() -> list[dict]:
    """Fetch once, print the parsed posts, and save one dated snapshot."""
    posts = ProductHuntConnector(first=20).fetch_posts()
    if not posts:
        print("[warn] Product Hunt returned 0 posts")
        return posts

    print(json.dumps(posts, indent=2))

    snapshot_date = posts[0]["launch_date"][:10]
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DATA_DIR / f"{snapshot_date}.json"
    out_path.write_text(json.dumps(posts, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(posts)} posts to {out_path}")
    return posts


if __name__ == "__main__":
    run()
