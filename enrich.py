"""RSS 티저 대신 원문 기사 본문을 가져오는 보강 단계."""

from __future__ import annotations

import logging

import trafilatura

logger = logging.getLogger(__name__)

MAX_CHARS = 6000


def fetch_full_text(url: str) -> str | None:
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return None
        text = trafilatura.extract(downloaded)
    except Exception:
        logger.exception("본문 추출 실패: %s", url)
        return None

    if not text:
        return None

    return text[:MAX_CHARS]
