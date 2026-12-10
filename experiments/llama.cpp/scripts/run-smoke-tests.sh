#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$ROOT/scripts/env.sh"
MODEL="$LLAMA_MODELS_DIR/Qwen3-4B-Q4_K_M.gguf"
CLI="$LLAMA_BUILD_DIR/bin/llama-cli"
SERVER="$LLAMA_BUILD_DIR/bin/llama-server"
[ -x "$CLI" ] || { echo "Missing llama-cli in $LLAMA_BUILD_DIR; build first." >&2; exit 2; }
[ -x "$SERVER" ] || { echo "Missing llama-server in $LLAMA_BUILD_DIR; build first." >&2; exit 2; }
[ -f "$MODEL" ] || { echo "Missing model; run scripts/download-model.sh." >&2; exit 2; }
TMP="$(mktemp -d)"
PORT="${LLAMA_SMOKE_PORT:-18084}"
KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
PID=""
cleanup() {
  if [ -n "$PID" ]; then kill "$PID" 2>/dev/null || true; wait "$PID" 2>/dev/null || true; fi
  rm -rf "$TMP"
}
trap cleanup EXIT
echo "=== CLI smoke ==="
nice -n 19 "$CLI" -m "$MODEL" --jinja --single-turn --simple-io \
  -ngl 99 -t 1 -c 1024 --temp 0.7 --top-p 0.8 --top-k 20 \
  --min-p 0 --presence-penalty 1.5 -n 32 --no-display-prompt \
  -p '只輸出 REPRODUCIBLE_CLI_OK /no_think' > "$TMP/cli.log" 2>&1
grep -q 'REPRODUCIBLE_CLI_OK' "$TMP/cli.log"
echo "CLI output marker found."
echo "=== HTTP server smoke ==="
"$SERVER" -m "$MODEL" --host 127.0.0.1 --port "$PORT" --api-key "$KEY" \
  --no-webui -ngl 99 -t 1 -c 1024 > "$TMP/server.log" 2>&1 &
PID=$!
READY=0
for _ in $(seq 1 60); do
  if curl --silent --fail -H "Authorization: Bearer $KEY" "http://127.0.0.1:$PORT/health" > "$TMP/health.json"; then READY=1; break; fi
  sleep 1
done
[ "$READY" -eq 1 ] || { cat "$TMP/server.log"; echo "Server did not become ready." >&2; exit 1; }
curl --silent --show-error --fail -H "Authorization: Bearer $KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model":"Qwen3-4B","messages":[{"role":"user","content":"只輸出 REPRODUCIBLE_HTTP_OK /no_think"}],"max_tokens":32,"stream":false}' \
  "http://127.0.0.1:$PORT/v1/chat/completions" > "$TMP/chat.json"
python3 - "$TMP/chat.json" <<'PY'
import json, sys
d=json.load(open(sys.argv[1], encoding="utf-8"))
content=d["choices"][0]["message"].get("content") or ""
print("HTTP assistant content:", content)
assert "REPRODUCIBLE_HTTP_OK" in content, content
PY
echo "Health and chat endpoint passed."
