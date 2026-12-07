#!/usr/bin/env bash
set -euo pipefail
mode="$1"
audit="$2"
output="$(mktemp -d)"
python3 -m http.server 8765 --bind 127.0.0.1 --directory . >"$output/server.log" 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true; rm -rf "$output"' EXIT
for i in {1..50}; do
  if curl --noproxy '*' -fsS http://127.0.0.1:8765/ >/dev/null; then break; fi
  sleep .2
done
curl --noproxy '*' -fsS http://127.0.0.1:8765/ >/dev/null
if [[ "$mode" == mobile ]]; then python3 tools/browser_validation.py; fi
flags=()
if [[ "$mode" == desktop ]]; then flags+=(--preset=desktop); fi
pages=(/pt-br/ /en/ /pt-br/case-studies/techmanage-test-isolation/ /en/ai-lab/retrieval-baseline/)
failed=0
for i in "${!pages[@]}"; do
  report="$output/lighthouse-$i.json"
  "$audit/node_modules/.bin/lighthouse" "http://127.0.0.1:8765${pages[$i]}" "${flags[@]}" --quiet --chrome-flags="--headless --no-sandbox --disable-dev-shm-usage --disable-background-networking" --output=json --output-path="$report" --only-categories=performance,accessibility,best-practices,seo
  if ! python3 - "$report" "$mode" "${pages[$i]}" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
assert not r.get("runtimeError"),r.get("runtimeError")
scores={k:round(v["score"]*100,2) for k,v in r["categories"].items()}
print("LIGHTHOUSE",sys.argv[2],sys.argv[3],scores,flush=True)
assert set(scores)=={"performance","accessibility","best-practices","seo"} and min(scores.values())>=95
PY
  then failed=1; fi
done
exit "$failed"
