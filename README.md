# AI News Bot

RSS로 AI 뉴스를 수집하고, 로컬 Ollama로 요약해 Discord에 자동 게시하는 봇. 맥북에서 launchd로 매일 아침 실행됩니다.

## 준비

1. [Ollama](https://ollama.com) 설치 후 모델 받고, 서비스로 상시 실행 등록:
   ```bash
   ollama pull qwen3.5:9b
   brew services start ollama
   ```
   **주의:** `ollama serve &`처럼 터미널에서 직접 백그라운드로 띄우면 macOS의 App Nap에 의해 스로틀링되어 요약 하나에 수십 배 느려질 수 있음(실제로 기사당 몇 초 걸릴 게 10분 이상 걸리는 문제를 겪었음). 반드시 `brew services`로 등록할 것.
2. Discord 채널 설정 → 연동 → 웹훅에서 `DISCORD_WEBHOOK_URL` 생성
3. 파이썬 가상환경 및 의존성 설치:
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

## 매일 자동 실행 설정 (launchd)

```bash
./launchd/install.sh <DISCORD_WEBHOOK_URL>
```

매일 오전 8시에 자동 실행되도록 등록됩니다. **맥이 잠자기 상태면 그 시각에는 실행되지 않고 건너뜁니다** (다음 실행 시각까지 대기). 로그는 `launchd/daily.log`에 남습니다.

지금 바로 한 번 테스트하려면:
```bash
launchctl start com.aiweekly.daily
tail -f launchd/daily.log
```

## 수동 실행

```bash
export DISCORD_WEBHOOK_URL=...
.venv/bin/python main.py
```

## 확장하는 법

- **새 뉴스 소스 추가**: `config.yaml`의 `sources`에 RSS 피드 이름/URL 추가
- **새 수집기 추가** (크롤러, SNS 등): `collectors/`에 `Collector` 인터페이스 구현체 추가
- **새 게시 대상 추가** (네이버블로그, 깃허브 등): `publishers/`에 `Publisher` 인터페이스 구현체 추가 후 `main.py`의 `PUBLISHERS`와 `config.yaml`의 `publishers`에 추가
- **다른 LLM으로 교체**: `summarizer/`에 이미 `ollama.py`(로컬), `gemini.py`(클라우드 무료 티어) 두 구현체가 있음. `config.yaml`의 `summarizer` 값을 `ollama`/`gemini`로 바꾸면 전환됨 (`gemini` 사용 시 `GEMINI_API_KEY` 환경변수 필요)
- **다시 클라우드(GitHub Actions)로 이전**: `summarizer`를 `gemini`로 바꾸고, GitHub 저장소 Secrets에 `GEMINI_API_KEY`/`DISCORD_WEBHOOK_URL` 등록 후 스케줄 워크플로만 추가하면 됨
