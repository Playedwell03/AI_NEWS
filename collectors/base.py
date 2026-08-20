"""수집기 공통 인터페이스."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Article:
    title: str
    url: str
    source: str
    published_at: datetime
    summary_source_text: str


class Collector(ABC):
    """모든 수집기(RSS, 크롤러, SNS 등)가 구현해야 하는 인터페이스."""

    @abstractmethod
    def collect(self) -> list[Article]:
        """새 기사 목록을 반환한다."""
        raise NotImplementedError
