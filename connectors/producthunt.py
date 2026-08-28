"""Product Hunt connector for recent product snapshots."""

import os
from pathlib import Path
from typing import Any, Dict, List

import requests
from dotenv import load_dotenv

from connectors.base import Connector, FetchResult

API_URL = "https://api.producthunt.com/v2/api/graphql"
QUERY = """
query RecentPosts($first: Int!) {
  posts(first: $first) {
    edges {
      node {
        id
        name
        tagline
        votesCount
        url
        createdAt
      }
    }
  }
}
"""


class ProductHuntConnector(Connector):
    """Fetch recent Product Hunt posts."""

    def __init__(self, first: int = 20, env_path: Path | None = None):
        self.name = "producthunt"
        self.first = first
        self.env_path = env_path or Path(__file__).resolve().parent.parent / "producthunt.env"

    def fetch_posts(self) -> List[Dict[str, Any]]:
        """Return only the fields needed for a local raw-data snapshot."""
        load_dotenv(self.env_path)
        token = os.getenv("PRODUCTHUNT_ACCESS_TOKEN")
        if not token:
            raise RuntimeError("PRODUCTHUNT_ACCESS_TOKEN is not configured")

        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            json={"query": QUERY, "variables": {"first": self.first}},
            timeout=15,
        )
        response.raise_for_status()
        payload: Dict[str, Any] = response.json()

        if payload.get("errors"):
            raise RuntimeError(f"Product Hunt API errors: {payload['errors']}")

        edges: List[Dict[str, Any]] = payload.get("data", {}).get("posts", {}).get("edges", [])
        posts = []
        for edge in edges:
            post = edge.get("node", {})
            posts.append({
                "name": post.get("name"),
                "tagline": post.get("tagline"),
                "votes": post.get("votesCount"),
                "url": post.get("url"),
                "launch_date": post.get("createdAt"),
            })

        return posts

    def fetch(self) -> FetchResult:
        """Fetch posts in the shared connector format."""
        posts = self.fetch_posts()
        items = [
            " ".join(part for part in (post["name"], post["tagline"]) if part)
            for post in posts
        ]

        return FetchResult(source_name=self.name, items=items)
