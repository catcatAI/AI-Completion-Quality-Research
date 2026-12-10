#!/usr/bin/env bash
set -euo pipefail
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$LAB_ROOT/scripts/env.sh"
if [ "$#" -lt 1 ]; then
  echo "Usage: LLAMA_THREADS=1 LLAMA_CONTEXT=4096 $0 /path/to/model.gguf [additional llama-cli arguments...]" >&2
  exit 2
fi
MODEL="$1"
shift
THREADS="${LLAMA_THREADS:-1}"
CTX="${LLAMA_CONTEXT:-4096}"
exec "$LLAMA_BUILD_DIR/bin/llama-cli" -m "$MODEL" --jinja --single-turn --simple-io -ngl 99 -t "$THREADS" -c "$CTX" "$@"
