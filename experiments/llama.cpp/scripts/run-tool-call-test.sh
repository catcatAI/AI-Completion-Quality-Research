#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$ROOT/scripts/env.sh"
MODEL="$LLAMA_MODELS_DIR/Qwen3-4B-Q4_K_M.gguf"
[ -f "$MODEL" ] || { echo "Missing model; run bash scripts/download-model.sh." >&2; exit 2; }
export LLAMA_API_KEY="${LLAMA_API_KEY:-$(python3 -c 'import secrets; print(secrets.token_hex(32))')}"
export LLAMA_PORT="${LLAMA_PORT:-18085}"
export LLAMA_CONTEXT="${LLAMA_CONTEXT:-4096}"
TMP="$(mktemp -d)"
PID=""
cleanup() {
  status=$?
  if [ -n "$PID" ]; then kill "$PID" 2>/dev/null || true; wait "$PID" 2>/dev/null || true; fi
  if [ "$status" -ne 0 ] && [ -f "$TMP/server.log" ]; then cat "$TMP/server.log" >&2; fi
  rm -rf "$TMP"
  exit "$status"
}
trap cleanup EXIT
bash "$ROOT/scripts/run-server-local.sh" "$MODEL" > "$TMP/server.log" 2>&1 &
PID=$!
READY=0
for _ in $(seq 1 60); do
  if curl --silent --fail -H "Authorization: Bearer $LLAMA_API_KEY" \
    "http://127.0.0.1:$LLAMA_PORT/health" > "$TMP/health.json"; then
    READY=1
    break
  fi
  sleep 1
done
[ "$READY" -eq 1 ] || { echo "Server did not become ready." >&2; exit 1; }
LLAMA_BASE_URL="http://127.0.0.1:$LLAMA_PORT" python3 "$ROOT/experiments/tool_call_roundtrip.py"
echo "TOOL_CALL_TEST_PASSED"
