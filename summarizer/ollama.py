"""로컬 Ollama를 사용한 요약기."""

from __future__ import annotations

import ollama

from collectors.base import Article
from summarizer.base import Summarizer

MODEL = "qwen3.5:9b"

PROMPT_TEMPLATE = """다음 AI 관련 기사를 한국어로 3~5줄로 요약해줘. 핵심 내용만 담고, 불필요한 수식어는 빼줘.

제목: {title}
본문: {body}
"""


class OllamaSummarizer(Summarizer):
    def __init__(self, model: str = MODEL):
        self.model = model

    def summarize(self, article: Article) -> str:
        prompt = PROMPT_TEMPLATE.format(
            title=article.title, body=article.summary_source_text
        )
        response = ollama.generate(model=self.model, prompt=prompt, think=False)
        return response.response.strip()
