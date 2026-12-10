#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
REPO="Qwen/Qwen3-4B-GGUF"
REVISION="bc640142c66e1fdd12af0bd68f40445458f3869b"
FILE="Qwen3-4B-Q4_K_M.gguf"
URL="https://huggingface.co/$REPO/resolve/$REVISION/$FILE"
EXPECTED_SIZE="2497280256"
EXPECTED_SHA="7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5"
DEST="$ROOT/models/$FILE"
mkdir -p "$ROOT/models"
if [ -f "$DEST" ]; then
  echo "Model already exists; verifying it."
else
  curl --fail --location --retry 3 --output "$DEST.part" "$URL"
  mv "$DEST.part" "$DEST"
fi
ACTUAL_SIZE="$(stat -L -c '%s' "$DEST")"
ACTUAL_SHA="$(sha256sum "$DEST" | awk '{print $1}')"
if [ "$ACTUAL_SIZE" != "$EXPECTED_SIZE" ] || [ "$ACTUAL_SHA" != "$EXPECTED_SHA" ]; then
  echo "Model integrity check failed." >&2
  echo "Expected bytes=$EXPECTED_SIZE sha256=$EXPECTED_SHA" >&2
  echo "Actual   bytes=$ACTUAL_SIZE sha256=$ACTUAL_SHA" >&2
  exit 1
fi
echo "Verified $REPO/$FILE"
echo "bytes=$ACTUAL_SIZE"
echo "sha256=$ACTUAL_SHA"
