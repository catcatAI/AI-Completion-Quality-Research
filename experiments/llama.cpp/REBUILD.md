# Rebuild this llama.cpp experiment on another Ubuntu-based Linux machine

This document rebuilds the software from source. It does not copy compiled binaries from the original computer.

## 1. Supported starting point

The tested host is Linux Mint 22.3 / Ubuntu 24.04 base with an Intel Arc B570. The steps below target Ubuntu 24.04-compatible systems with a working Vulkan-capable GPU and driver. Other distributions and GPUs require package/driver adjustments.

Install prerequisites (this is an explicit system-level step; the scripts do not silently use sudo):

```bash
sudo apt update
sudo apt install -y \
  build-essential git cmake ninja-build pkg-config curl ca-certificates \
  python3 vulkan-tools libvulkan-dev mesa-vulkan-drivers glslc spirv-headers
```

For HTTPS-enabled llama-server builds, install `libssl-dev` before building. The original experiment did not find OpenSSL development files, so its server was HTTP-only and loopback-bound.

Check that the GPU driver and Vulkan loader work:

```bash
vulkaninfo --summary
```

The output should list the intended physical GPU. On Intel/AMD open-source Mesa systems, `mesa-vulkan-drivers` supplies the Vulkan ICD; NVIDIA systems need the matching vendor driver instead. Seeing only llvmpipe means the software Vulkan driver is active, not the intended hardware acceleration.

## 2. Obtain this experiment package

Clone the ACQJ research repository, or download this directory while preserving its structure. Then enter the llama.cpp experiment directory.

```bash
git clone https://github.com/catcatAI/AI-Completion-Quality-Research.git
cd AI-Completion-Quality-Research/experiments/llama.cpp
```

If you copied only this folder, run all scripts from its own `scripts/` paths; scripts resolve the package root relative to themselves.

## 3. Fetch the pinned llama.cpp source and build

```bash
bash scripts/prepare-source.sh
bash scripts/build-vulkan-portable.sh
```

The source script checks out commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`. The portable build defaults to `GGML_NATIVE=OFF` so the binary is not tied to the build CPU. To reproduce the original host-specific compiler option, set `LLAMA_GGML_NATIVE=ON` and record that choice.

## 4. Download and verify the model

```bash
bash scripts/download-model.sh
```

The model is not stored in Git because it is approximately 2.5 GB. The script downloads the pinned public file and rejects it if size or SHA-256 differs from the manifest.

## 5. Run the smoke tests

```bash
bash scripts/run-smoke-tests.sh
```

The script performs a short CLI generation and starts a local HTTP server on loopback for health and chat checks. It creates a temporary API key and terminates the server on exit.

For the tool-call round trip, run the server and test harness in one shell so the temporary key is inherited by the client without putting it in shell history:

```bash
export LLAMA_API_KEY="$(openssl rand -hex 32)"
export LLAMA_PORT=18085
bash scripts/run-server-local.sh models/Qwen3-4B-Q4_K_M.gguf > /tmp/llama-server.log 2>&1 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true; wait "$SERVER_PID" 2>/dev/null || true' EXIT
for i in $(seq 1 60); do
  curl --silent --fail -H "Authorization: Bearer $LLAMA_API_KEY" \
    "http://127.0.0.1:$LLAMA_PORT/health" >/dev/null && break
  sleep 1
done
LLAMA_BASE_URL="http://127.0.0.1:$LLAMA_PORT" python3 experiments/tool_call_roundtrip.py
```

The script asks the model to call a small local addition function, validates the exact arguments, executes the function in the test harness, sends the tool result back, and checks that the model's final answer contains 42. The launcher removes the API key from the server process environment after passing it as a command-line option; use only a temporary key on a loopback-only test server.

## 6. What to record for every replication

- OS release, kernel, CPU, RAM, GPU, PCI vendor/device IDs.
- GPU driver, Vulkan loader and physical-device API versions.
- GCC/G++, CMake, Ninja and glslc versions.
- Exact llama.cpp commit and all CMake flags.
- Model repository, file, byte count and SHA-256.
- Context size, CPU threads, GPU layers, sampling settings and prompt.
- Raw request/response, exit status, elapsed time, token counts and memory use.
- Any warnings/errors and whether they affected the actual task.

Do not compare tokens/s across machines without controlling model bytes, backend, context, sampling, output length, power/thermal state and competing workloads.

## 7. Security and privacy

- The server launcher binds to `127.0.0.1` by default and requires an API key.
- Do not bind to `0.0.0.0` or expose this HTTP-only build to a network.
- Never commit API keys, personal absolute paths, machine identifiers, or unredacted environment dumps.
- Model weights and compiled build outputs are excluded from Git; their immutable identities are recorded instead.
