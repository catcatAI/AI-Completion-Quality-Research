#!/usr/bin/env bash
set -euo pipefail
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$LAB_ROOT/scripts/env.sh"
echo "=== Vulkan physical devices ==="
vulkaninfo --summary | grep -E '^(GPU[0-9]+:|[[:space:]]+(apiVersion|driverVersion|vendorID|deviceID|deviceType|deviceName|driverName|driverInfo)[[:space:]]*=)'
echo
echo "=== llama.cpp Vulkan backend artifacts ==="
find "$LLAMA_BUILD_DIR/bin" -maxdepth 1 -type f -executable -printf '%f\n' 2>/dev/null | sort
