#!/usr/bin/env bash
# Source this file; paths are resolved relative to this checkout.
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
export LLAMA_LAB_ROOT="$LAB_ROOT"
export LLAMA_CPP_DIR="$LAB_ROOT/src/llama.cpp"
export LLAMA_BUILD_DIR="$LAB_ROOT/build/vulkan"
export LLAMA_MODELS_DIR="$LAB_ROOT/models"
if [ -d "$LLAMA_BUILD_DIR/bin" ]; then
  export PATH="$LLAMA_BUILD_DIR/bin:$PATH"
fi
for d in \
  "$LAB_ROOT/toolchain/python/cmake/data/bin" \
  "$LAB_ROOT/toolchain/python/bin"; do
  if [ -d "$d" ]; then export PATH="$d:$PATH"; fi
done
for d in "$LLAMA_BUILD_DIR/bin" "$LAB_ROOT/toolchain/shaderc/usr/lib/x86_64-linux-gnu"; do
  if [ -d "$d" ]; then
    export LD_LIBRARY_PATH="$d${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  fi
done
