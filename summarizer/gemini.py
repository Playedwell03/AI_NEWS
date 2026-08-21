"""Gemini 무료 티어를 사용한 요약기."""

from __future__ import annotations

from google import genai

from collectors.base import Article
from summarizer.base import Summarizer

MODEL = "gemini-2.5-flash"

PROMPT_TEMPLATE = """다음 AI 관련 기사를 한국어로 5~8줄로 상세히 요약해줘.
- 무슨 일이 있었는지 구체적으로 (등장하는 회사/제품/인물 이름, 수치, 일정 등 포함)
- 왜 중요한지/어떤 영향이 있는지
- 불필요한 수식어나 뻔한 도입부는 빼고 정보 위주로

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
