#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$ROOT/scripts/env.sh"
SRC="$ROOT/src/llama.cpp"
BUILD="${LLAMA_BUILD_DIR:-$ROOT/build/vulkan}"
PIN="e571a692a21a9588bbd591c1f730f77cb2d8e963"
if [ ! -f "$SRC/CMakeLists.txt" ]; then
  echo "Missing source. Run: bash scripts/prepare-source.sh" >&2
  exit 2
fi
ACTUAL="$(git -C "$SRC" rev-parse HEAD)"
if [ "$ACTUAL" != "$PIN" ]; then
  echo "Refusing to build unexpected source revision: $ACTUAL (expected $PIN)" >&2
  exit 2
fi
for cmd in cmake ninja c++ glslc; do
  command -v "$cmd" >/dev/null 2>&1 || {
    echo "Missing dependency: $cmd. See REBUILD.md for Ubuntu packages." >&2
    exit 2
  }
done
NATIVE="${LLAMA_GGML_NATIVE:-OFF}"
VULKAN_ARGS=()
if [ -f "$ROOT/toolchain/vulkan/usr/include/vulkan/vulkan.h" ] && [ -f "$ROOT/toolchain/vulkan/usr/lib/x86_64-linux-gnu/libvulkan.so" ]; then
  VULKAN_ARGS+=("-DVulkan_INCLUDE_DIR=$ROOT/toolchain/vulkan/usr/include")
  VULKAN_ARGS+=("-DVulkan_LIBRARY=$ROOT/toolchain/vulkan/usr/lib/x86_64-linux-gnu/libvulkan.so")
  VULKAN_ARGS+=("-DVulkan_GLSLC_EXECUTABLE=$ROOT/toolchain/shaderc/usr/bin/glslc")
fi
cmake -S "$SRC" -B "$BUILD" -G Ninja \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_VULKAN=ON \
  "-DGGML_NATIVE=$NATIVE" \
  -DLLAMA_BUILD_UI=OFF \
  -DLLAMA_USE_PREBUILT_UI=OFF \
  "${VULKAN_ARGS[@]}"
nice -n 19 ninja -C "$BUILD" -j1 llama-cli llama-server llama-bench
echo "Build complete. Source=$ACTUAL GGML_NATIVE=$NATIVE"
