#!/usr/bin/env bash
set -euo pipefail
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$LAB_ROOT/scripts/env.sh"
if [ "$#" -lt 1 ]; then
  echo "Usage: LLAMA_API_KEY=... [LLAMA_PORT=8080] $0 /path/to/model.gguf [additional llama-server arguments...]" >&2
  exit 2
fi
if [ -z "${LLAMA_API_KEY:-}" ]; then
  echo "Refusing to start without LLAMA_API_KEY. Generate one with: export LLAMA_API_KEY=\$(openssl rand -hex 32)" >&2
  exit 2
fi
MODEL="$1"
shift
PORT="${LLAMA_PORT:-8080}"
THREADS="${LLAMA_THREADS:-1}"
CTX="${LLAMA_CONTEXT:-4096}"
exec env -u LLAMA_API_KEY "$LLAMA_BUILD_DIR/bin/llama-server" -m "$MODEL" --host 127.0.0.1 --port "$PORT" --api-key "$LLAMA_API_KEY" --no-webui -ngl 99 -t "$THREADS" -c "$CTX" "$@"
