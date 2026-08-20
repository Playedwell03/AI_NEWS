"""Gemini 무료 티어를 사용한 요약기."""

from __future__ import annotations

from google import genai

from collectors.base import Article
from summarizer.base import Summarizer

MODEL = "gemini-2.5-flash"

PROMPT_TEMPLATE = """다음 AI 관련 기사를 한국어로 3~5줄로 요약해줘. 핵심 내용만 담고, 불필요한 수식어는 빼줘.

제목: {title}
본문: {body}
"""


class GeminiSummarizer(Summarizer):
    def __init__(self, api_key: str):
        self._client = genai.Client(api_key=api_key)

    def summarize(self, article: Article) -> str:
        prompt = PROMPT_TEMPLATE.format(
            title=article.title, body=article.summary_source_text
        )
        response = self._client.models.generate_content(
            model=MODEL, contents=prompt
        )
        return response.text.strip()
