#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
REPO="https://github.com/ggml-org/llama.cpp.git"
PIN="e571a692a21a9588bbd591c1f730f77cb2d8e963"
DEST="$ROOT/src/llama.cpp"
mkdir -p "$ROOT/src"
if [ ! -d "$DEST/.git" ]; then
  git clone --filter=blob:none "$REPO" "$DEST"
fi
if [ "$(git -C "$DEST" rev-parse HEAD 2>/dev/null || true)" != "$PIN" ]; then
  git -C "$DEST" fetch --depth 1 origin "$PIN"
  git -C "$DEST" checkout --detach "$PIN"
fi
ACTUAL="$(git -C "$DEST" rev-parse HEAD)"
if [ "$ACTUAL" != "$PIN" ]; then
  echo "Source pin mismatch: expected $PIN, got $ACTUAL" >&2
  exit 1
fi
echo "llama.cpp source pinned at $ACTUAL"
