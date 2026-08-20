# AI News Bot

RSS로 AI 뉴스를 수집하고, Gemini로 요약해 Discord에 자동 게시하는 봇. 매일 아침 GitHub Actions로 실행됩니다.

## 필요한 GitHub Secrets

저장소 Settings → Secrets and variables → Actions 에서 등록:

- `GEMINI_API_KEY`: [Google AI Studio](https://aistudio.google.com/apikey)에서 발급
- `DISCORD_WEBHOOK_URL`: 디스코드 채널 설정 → 연동 → 웹훅에서 생성

## 로컬 실행

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=...
export DISCORD_WEBHOOK_URL=...
python main.py
```

## 확장하는 법

- **새 뉴스 소스 추가**: `config.yaml`의 `sources`에 RSS 피드 이름/URL 추가
- **새 수집기 추가** (크롤러, SNS 등): `collectors/`에 `Collector` 인터페이스 구현체 추가 후 `main.py`의 `SUMMARIZERS`/수집 로직에 연결
- **새 게시 대상 추가** (네이버블로그, 깃허브 등): `publishers/`에 `Publisher` 인터페이스 구현체 추가 후 `main.py`의 `PUBLISHERS`와 `config.yaml`의 `publishers`에 추가
- **다른 LLM으로 교체**: `summarizer/`에 `Summarizer` 인터페이스 구현체 추가 후 `main.py`의 `SUMMARIZERS`와 `config.yaml`의 `summarizer`에 지정
- **다른 실행 인프라로 이전**: `python main.py` 하나만 실행하면 되므로, `.github/workflows/daily.yml` 대신 다른 스케줄러(Railway, cron 서버 등)에서 동일 명령을 실행하도록 바꾸면 됨
