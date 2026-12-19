#!/usr/bin/env bash
# shot.sh <htmlfile> <shotname> <out.png> [w] [h]
F="$1"; S="$2"; O="$3"; W="${4:-540}"; H="${5:-960}"
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=$W,$H --virtual-time-budget=4000 \
  --screenshot="$O" "file://$F?shot=$S" > /tmp/chrome.log 2>&1
echo "exit=$? $(ls -la "$O" 2>/dev/null | awk '{print $5}') bytes -> $O"
