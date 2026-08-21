"""Discord 웹훅 게시기."""

from __future__ import annotations

import logging
import time

import requests

from collectors.base import Article
from publishers.base import Publisher

logger = logging.getLogger(__name__)

MAX_DESCRIPTION_CHARS = 4000  # Discord 임베드 description 제한(4096)에 여유를 둠
POST_INTERVAL_SECONDS = 1  # 웹훅 연속 호출 사이 최소 간격
EMBED_COLOR = 0x5865F2


class DiscordPublisher(Publisher):
    """다중 임베드 배치 게시 시 Discord 쪽에서 원인 불명의 500 에러가 발생해,
    안정성을 위해 임베드 1개당 메시지 1개로 게시한다."""

    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def publish(self, items: list[tuple[Article, str]]) -> list[Article]:
        published: list[Article] = []

        for article, summary in items:
            embed = _to_embed(article, summary)
            try:
                response = requests.post(
                    self.webhook_url, json={"embeds": [embed]}, timeout=15
                )
                response.raise_for_status()
            except requests.RequestException:
                logger.exception("Discord 게시 실패: %s", article.url)
                continue
            published.append(article)
            time.sleep(POST_INTERVAL_SECONDS)

        return published


def _to_embed(article: Article, summary: str) -> dict:
    if len(summary) > MAX_DESCRIPTION_CHARS:
        summary = summary[: MAX_DESCRIPTION_CHARS - 1] + "…"
    return {
        "title": article.title,
        "url": article.url,
        "description": summary,
        "footer": {"text": article.source},
        "color": EMBED_COLOR,
    }
