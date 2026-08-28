"""Shared connector interface.

A connector's job is narrow: fetch raw text items (post titles, bodies,
top-level comments) from one source for a given lookback window, and
return them as a flat list of plain strings. Nothing about trend
detection or storage belongs here.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class FetchResult:
    source_name: str      # e.g. "reddit:MakeupAddiction"
    items: List[str]      # raw text blobs (title, selftext, comment bodies)


class Connector:
    """Base class every connector should subclass."""

    name: str = "base"

    def fetch(self) -> FetchResult:
        raise NotImplementedError
