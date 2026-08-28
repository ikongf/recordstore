"""RSS connector.

Fetches an RSS 2.0 feed and returns each item's title + description as
a plain text blob. No auth required. Uses stdlib xml.etree (no extra
dependency) since RSS is simple, well-formed XML from these sources.
"""

import re
import xml.etree.ElementTree as ET

import requests

from connectors.base import Connector, FetchResult

USER_AGENT = "Mozilla/5.0 (trend-radar-v0 personal research script)"

_TAG_RE = re.compile(r"<[^>]+>")


def _strip_html(text: str) -> str:
    """Descriptions often contain embedded HTML/CDATA markup; strip it
    down to plain text so downstream keyword extraction isn't polluted
    with tag names/attributes."""
    return _TAG_RE.sub(" ", text or "").strip()


class RSSConnector(Connector):
    def __init__(self, feed_url: str, label: str):
        self.feed_url = feed_url
        self.name = f"rss:{label}"

    def fetch(self) -> FetchResult:
        headers = {"User-Agent": USER_AGENT}
        resp = requests.get(self.feed_url, headers=headers, timeout=15)
        resp.raise_for_status()

        root = ET.fromstring(resp.content)

        items = []
        for item in root.iter("item"):
            title_el = item.find("title")
            desc_el = item.find("description")
            title = _strip_html(title_el.text if title_el is not None else "")
            desc = _strip_html(desc_el.text if desc_el is not None else "")
            text = (title or "").strip()
            if desc:
                text = f"{text} {desc}".strip()
            if text:
                items.append(text)

        return FetchResult(source_name=self.name, items=items)
