"""AI 뉴스 수집 -> 요약 -> 게시 파이프라인 실행 진입점."""

from __future__ import annotations

import logging
import os

import yaml

import state
from enrich import fetch_full_text
from collectors.rss import RSSCollector
from publishers.discord import DiscordPublisher
from summarizer.gemini import GeminiSummarizer
from summarizer.ollama import OllamaSummarizer

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

SUMMARIZERS = {
    "gemini": lambda: GeminiSummarizer(api_key=_require_env("GEMINI_API_KEY")),
    "ollama": lambda: OllamaSummarizer(),
}

PUBLISHERS = {
    "discord": lambda: DiscordPublisher(webhook_url=_require_env("DISCORD_WEBHOOK_URL")),
}


def _require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"환경변수 {name}가 설정되어 있지 않습니다.")
    return value


def main() -> None:
    with open("config.yaml", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    seen = state.load_seen()

    collector = RSSCollector(config["sources"])
    articles = [a for a in collector.collect() if a.url and a.url not in seen]

    if not articles:
        logger.info("신규 기사가 없습니다.")
        return

    summarizer = SUMMARIZERS[config["summarizer"]]()

    items = []
    for article in articles:
        full_text = fetch_full_text(article.url)
        if full_text:
            article.summary_source_text = full_text

        try:
            summary = summarizer.summarize(article)
        except Exception:
            logger.exception("요약 실패: %s", article.url)
            continue
        items.append((article, summary))

    if not items:
        logger.info("요약에 성공한 기사가 없습니다.")
        return

    published_urls: set[str] = set()
    for name in config["publishers"]:
        publisher = PUBLISHERS[name]()
        published = publisher.publish(items)
        published_urls.update(a.url for a in published)
        logger.info("%s: %d개 게시", name, len(published))

    if published_urls:
        state.save_seen(seen | published_urls)


if __name__ == "__main__":
    main()
