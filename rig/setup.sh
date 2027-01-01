#!/bin/bash
# One-time setup for a fresh session. Run from anywhere: bash rig/setup.sh
set -e
python3 -c "import playwright, PIL, numpy" 2>/dev/null || pip install --break-system-packages -q playwright pillow numpy
python3 - <<'PY' 2>/dev/null || python3 -m playwright install chromium
from playwright.sync_api import sync_playwright
p = sync_playwright().start(); p.chromium.launch().close(); p.stop()
PY
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg) || echo "ffmpeg missing: install it"
if [ ! -f /home/claude/pcc-dev/public/index.html ]; then
  echo "Game not found. Attach jmhay46/pcc-dev (read access) and: git clone --depth 1 https://github.com/jmhay46/pcc-dev /home/claude/pcc-dev"
  exit 1
fi
echo "dev build: $(sed -n 129p /home/claude/pcc-dev/public/index.html | grep -o 'build [0-9]\+')"
echo "rig ready"
