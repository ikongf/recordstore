"""Premier League news connector for FPL signals.

Fetches FPL-related news articles from premierleague.com.
Extracts article titles + snippets. No auth required.
"""

import requests
from typing import List

from connectors.base import Connector, FetchResult

USER_AGENT = "Mozilla/5.0 (trend-radar-fpl personal research script)"


class FPLNewsConnector(Connector):
    """Fetch FPL news from premierleague.com."""

    def __init__(self, label: str = "FPL"):
        self.name = f"pl-news:{label}"
        # Use the PL news API endpoint if available, otherwise scrape
        self.base_url = "https://www.premierleague.com/en/news"

    def fetch(self) -> FetchResult:
        """Fetch FPL news articles from PL website."""
        items = []

        try:
            from bs4 import BeautifulSoup

            headers = {"User-Agent": USER_AGENT}
            resp = requests.get(self.base_url, headers=headers, timeout=15)
            resp.raise_for_status()

            soup = BeautifulSoup(resp.text, "html.parser")

            # Extract all text content and split into potential articles
            # Look for common article indicators (h2, h3 tags, or divs with text)
            
            # Try to find content divs
            content_areas = soup.find_all(["h2", "h3"], limit=40)
            
            for heading in content_areas:
                heading_text = heading.get_text(strip=True)
                # Get the paragraph after the heading if available
                next_p = heading.find_next("p")
                desc_text = next_p.get_text(strip=True) if next_p else ""

                # Combine heading + description
                item_text = f"{heading_text} {desc_text}".strip()
                if item_text and len(item_text) > 10:
                    items.append(item_text)

            if not items:
                # Fallback: extract all visible text from body
                body = soup.find("body")
                if body:
                    # Get all text, split into chunks
                    text = body.get_text(" ", strip=True)
                    # Split on common sentence boundaries and filter
                    sentences = [s.strip() for s in text.split(".") if len(s.strip()) > 15]
                    items = sentences[:50]  # Take first 50 "sentences"

            if not items:
                raise RuntimeError("No content extracted from page")

        except Exception as e:
            raise RuntimeError(f"Failed to fetch FPL news from {self.base_url}: {e}")

        return FetchResult(source_name=self.name, items=items)
