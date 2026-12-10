#!/usr/bin/env bash
# Source this file; paths are resolved relative to this checkout.
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
export LLAMA_LAB_ROOT="$LAB_ROOT"
export LLAMA_CPP_DIR="$LAB_ROOT/src/llama.cpp"
export LLAMA_BUILD_DIR="${LLAMA_BUILD_DIR:-$LAB_ROOT/build/vulkan}"
export LLAMA_MODELS_DIR="$LAB_ROOT/models"

# Local toolchain paths (the rebuild guide on a fresh host uses distro packages).
export PATH="$LAB_ROOT/toolchain/python/cmake/data/bin:$LAB_ROOT/toolchain/python/bin:$LAB_ROOT/toolchain/shaderc/usr/bin:$PATH"
export LD_LIBRARY_PATH="$LAB_ROOT/toolchain/shaderc/usr/lib/x86_64-linux-gnu:$LAB_ROOT/toolchain/vulkan/usr/lib/x86_64-linux-gnu:$LLAMA_BUILD_DIR/bin${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export PKG_CONFIG_PATH="$LAB_ROOT/toolchain/vulkan/usr/lib/x86_64-linux-gnu/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
export CMAKE_PREFIX_PATH="$LAB_ROOT/toolchain/spirv/usr${CMAKE_PREFIX_PATH:+:$CMAKE_PREFIX_PATH}"
