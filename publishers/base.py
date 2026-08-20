"""게시기 공통 인터페이스."""

from __future__ import annotations

from abc import ABC, abstractmethod

from collectors.base import Article


class Publisher(ABC):
    @abstractmethod
    def publish(self, items: list[tuple[Article, str]]) -> list[Article]:
        """(기사, 요약) 목록을 게시한다. 게시에 성공한 기사 목록을 반환한다."""
        raise NotImplementedError
