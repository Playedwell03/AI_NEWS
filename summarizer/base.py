"""요약기 공통 인터페이스."""

from __future__ import annotations

from abc import ABC, abstractmethod

from collectors.base import Article


class Summarizer(ABC):
    @abstractmethod
    def summarize(self, article: Article) -> str:
        """기사를 한국어로 요약한 문자열을 반환한다."""
        raise NotImplementedError
