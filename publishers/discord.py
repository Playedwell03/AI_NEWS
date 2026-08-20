"""Discord 웹훅 게시기."""

from __future__ import annotations

import logging

import requests

from collectors.base import Article
from publishers.base import Publisher

logger = logging.getLogger(__name__)

MAX_EMBEDS_PER_MESSAGE = 10  # Discord 웹훅 제약
EMBED_COLOR = 0x5865F2


class DiscordPublisher(Publisher):
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def publish(self, items: list[tuple[Article, str]]) -> list[Article]:
        published: list[Article] = []

        for i in range(0, len(items), MAX_EMBEDS_PER_MESSAGE):
            batch = items[i : i + MAX_EMBEDS_PER_MESSAGE]
            embeds = [_to_embed(article, summary) for article, summary in batch]
            try:
                response = requests.post(
                    self.webhook_url, json={"embeds": embeds}, timeout=15
                )
                response.raise_for_status()
            except requests.RequestException:
                logger.exception("Discord 게시 실패 (%d개 기사)", len(batch))
                continue
            published.extend(article for article, _ in batch)

        return published


def _to_embed(article: Article, summary: str) -> dict:
    return {
        "title": article.title,
        "url": article.url,
        "description": summary,
        "footer": {"text": article.source},
        "color": EMBED_COLOR,
    }
