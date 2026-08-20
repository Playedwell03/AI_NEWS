#!/usr/bin/env bash
set -euo pipefail

# 사용법: ./launchd/install.sh <DISCORD_WEBHOOK_URL>

if [ $# -ne 1 ]; then
  echo "사용법: $0 <DISCORD_WEBHOOK_URL>" >&2
  exit 1
fi

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEBHOOK_URL="$1"
PLIST_DEST="$HOME/Library/LaunchAgents/com.aiweekly.daily.plist"

sed -e "s|__REPO_DIR__|${REPO_DIR}|g" \
    -e "s|__DISCORD_WEBHOOK_URL__|${WEBHOOK_URL}|g" \
    "${REPO_DIR}/launchd/com.aiweekly.daily.plist" > "${PLIST_DEST}"

launchctl unload "${PLIST_DEST}" 2>/dev/null || true
launchctl load "${PLIST_DEST}"

echo "설치 완료: 매일 오전 8시(맥이 켜져있을 때) 자동 실행됩니다."
echo "지금 바로 테스트하려면: launchctl start com.aiweekly.daily"
echo "로그 확인: ${REPO_DIR}/launchd/daily.log"
