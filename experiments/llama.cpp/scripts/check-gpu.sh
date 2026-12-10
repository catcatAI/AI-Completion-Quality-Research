#!/usr/bin/env bash
set -euo pipefail
LAB_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
echo "=== Vulkan physical devices ==="
vulkaninfo --summary | grep -E '^(GPU[0-9]+:|[[:space:]]+(apiVersion|driverVersion|vendorID|deviceID|deviceType|deviceName|driverName|driverInfo)[[:space:]]*=)'
echo
echo "=== llama.cpp Vulkan backend artifacts ==="
find "$LAB_ROOT/build/vulkan/bin" -maxdepth 1 -type f -executable -printf '%f\n' 2>/dev/null | sort
