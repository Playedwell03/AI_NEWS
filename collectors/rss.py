"""RSS 피드 수집기."""

from __future__ import annotations

import logging
import re
from datetime import datetime, timedelta, timezone

import feedparser

from collectors.base import Article, Collector

logger = logging.getLogger(__name__)

LOOKBACK = timedelta(hours=24)


class RSSCollector(Collector):
    def __init__(self, sources: list[dict]):
        self.sources = sources

    def collect(self) -> list[Article]:
        cutoff = datetime.now(timezone.utc) - LOOKBACK
        articles: list[Article] = []

        for source in self.sources:
            name = source["name"]
            url = source["url"]
            try:
                feed = feedparser.parse(url)
            except Exception:
                logger.exception("RSS 피드 조회 실패: %s (%s)", name, url)
                continue

            if feed.bozo and not feed.entries:
                logger.warning("RSS 피드 파싱 실패: %s (%s)", name, url)
                continue

            for entry in feed.entries:
                published_at = _parse_published(entry)
                if published_at is None or published_at < cutoff:
                    continue

                articles.append(
                    Article(
                        title=entry.get("title", "").strip(),
                        url=entry.get("link", "").strip(),
                        source=name,
                        published_at=published_at,
                        summary_source_text=_extract_text(entry),
                    )
                )

        return articles


def _parse_published(entry) -> datetime | None:
    time_struct = entry.get("published_parsed") or entry.get("updated_parsed")
    if time_struct is None:
        return None
    return datetime(*time_struct[:6], tzinfo=timezone.utc)


def _extract_text(entry) -> str:
    raw = entry.get("summary") or entry.get("description") or entry.get("title", "")
    return re.sub(r"<[^>]+>", " ", raw).strip()
