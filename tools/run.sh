#!/usr/bin/env bash
# run.sh mode...  -> PASS/FAIL plus a JSON line per mode.
# Needs sim.html from: python3 tools/mksim.py nightshift.html
DIR="$(cd "$(dirname "$0")" && pwd)"
PROF="${PROF:-/tmp/nightshift-sim-profile}"
mkdir -p "$PROF"
for m in "$@"; do
  raw=$(google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --user-data-dir="$PROF" --window-size=412,915 --virtual-time-budget=25000 \
    --dump-dom "file://$DIR/sim.html?debug=1&mode=$m" 2>/dev/null | grep -o 'RESULT {.*' | sed 's/^RESULT //')
  json=$(printf '%s' "$raw" | sed 's#</pre>.*##')
  printf '%s' "$json" > "/tmp/nightshift-sim-$m.json"
  errs=$(printf '%s' "$json" | python3 -c 'import sys,json
d=json.load(sys.stdin); print("PASS" if d.get("errors")==[] and not d.get("crash") else "FAIL")' 2>/dev/null || echo "NOJSON")
  printf '%s %s %s\n' "$m" "$errs" "$(printf '%s' "$json" | head -c 400)"
done
