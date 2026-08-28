"""SQLite storage for per-day, per-source term mention counts.

Schema is intentionally minimal for v0: one row per (date, source,
term) with a count. This is enough to compute a rolling baseline
(average count over the preceding N days) and compare it to today's
count to detect acceleration.
"""

import sqlite3
from pathlib import Path
from typing import Dict, List, Tuple

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "trendradar.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS term_counts (
    date TEXT NOT NULL,      -- YYYY-MM-DD
    source TEXT NOT NULL,    -- e.g. "rss:allure"
    term TEXT NOT NULL,
    count INTEGER NOT NULL,
    PRIMARY KEY (date, source, term)
);
"""


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute(SCHEMA)
    conn.commit()
    return conn


def upsert_counts(
    conn: sqlite3.Connection, date: str, source: str, counts: Dict[str, int]
) -> None:
    """Insert or replace today's counts for a given date+source.

    Uses INSERT OR REPLACE so re-running main.py on the same day is
    idempotent (safe to re-run without double-counting).
    """
    rows: List[Tuple[str, str, str, int]] = [
        (date, source, term, count) for term, count in counts.items()
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO term_counts (date, source, term, count) "
        "VALUES (?, ?, ?, ?)",
        rows,
    )
    conn.commit()


def get_baseline_avg(
    conn: sqlite3.Connection, source: str, term: str, before_date: str, window_days: int
) -> float:
    """Average daily count for `term` in `source` over the `window_days`
    days strictly before `before_date`. Returns 0.0 if no history."""
    cur = conn.execute(
        """
        SELECT AVG(count) FROM (
            SELECT count FROM term_counts
            WHERE source = ? AND term = ? AND date < ?
            ORDER BY date DESC
            LIMIT ?
        )
        """,
        (source, term, before_date, window_days),
    )
    row = cur.fetchone()
    return float(row[0]) if row and row[0] is not None else 0.0


def get_history_day_count(conn: sqlite3.Connection, source: str, before_date: str) -> int:
    """Number of distinct prior days of history stored for a source
    (used to decide whether we have enough baseline data to trust a
    spike signal yet)."""
    cur = conn.execute(
        "SELECT COUNT(DISTINCT date) FROM term_counts WHERE source = ? AND date < ?",
        (source, before_date),
    )
    row = cur.fetchone()
    return int(row[0]) if row and row[0] is not None else 0
