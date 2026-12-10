# Reproducibility manifest — llama.cpp local Vulkan experiment

Date: 2026-12-10
Status: first working baseline; not yet a cross-machine reproduction.

## Immutable source and model inputs

| Component | Pinned identity |
|---|---|
| llama.cpp | `ggml-org/llama.cpp` |
| llama.cpp commit | `e571a692a21a9588bbd591c1f730f77cb2d8e963` |
| Model repository | `Qwen/Qwen3-4B-GGUF` |
| Model repository revision | `bc640142c66e1fdd12af0bd68f40445458f3869b` |
| Model file | `Qwen3-4B-Q4_K_M.gguf` |
| Model bytes | `2497280256` |
| Model SHA-256 | `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5` |
| GGUF format | v3 |
| Model license recorded by repository | Apache-2.0 |

The model binary is deliberately not committed. The downloader verifies the exact byte count and SHA-256 before accepting it.

## Build configuration used for the observed run

- OS: Linux Mint 22.3 Zena (Ubuntu 24.04 base)
- Kernel: 7.0.0-44-generic
- CPU: Intel Core i5-12400F, 6 cores / 12 threads
- RAM: 16 GiB
- GPU: Intel Arc B570 (BMG G21, PCI vendor/device 8086:e20c)
- Vulkan driver: Mesa 25.2.8-0ubuntu0.24.04.5
- Vulkan instance: 1.3.275; physical-device API: 1.4.318
- GCC/G++: 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1)
- CMake: 4.5.1 (Python wheel)
- Ninja: 1.13.2 (Python wheel)
- glslc: 2023.8-1build1 (locally extracted Ubuntu package)
- Vulkan headers / loader development files: Ubuntu 24.04 package version 1.3.275.0-1build1
- SPIRV-Headers: 1.6.1+1.4.309.0-1~ubuntu0.24.04.2
- shaderc runtime: 2023.8-1build1
- CMake build type: Release
- `GGML_VULKAN=ON`
- `GGML_NATIVE=ON` for this host-specific build
- Build parallelism: 1
- Runtime: 1 CPU thread; request 99 GPU layers; 1,024 context for the first direct smoke test

Important: `GGML_NATIVE=ON` creates a host-optimized build. For a more portable binary on another CPU, use `GGML_NATIVE=OFF`; that is a different build configuration and should be recorded as such.

## Model inference parameters used for Qwen3 non-thinking smoke tests

- temperature: 0.7
- top_p: 0.8
- top_k: 20
- min_p: 0
- presence_penalty: 1.5
- Qwen3 non-thinking marker: `/no_think`

Record the exact prompt, context size, output token cap, sampling parameters, backend, GPU layer count and llama.cpp commit for every future comparison.

## Rebuild entry points

- `scripts/prepare-source.sh`: obtain and checkout the pinned upstream commit.
- `scripts/build-vulkan-portable.sh`: configure and build using system CMake/Ninja and Vulkan SDK packages.
- `scripts/download-model.sh`: download the pinned GGUF and verify SHA-256.
- `scripts/run-cli.sh`: run the local CLI.
- `scripts/run-server-local.sh`: run an API server bound only to loopback.
- `scripts/run-smoke-tests.sh`: repeat a short CLI + HTTP health/chat smoke test.
- `experiments/tool_call_roundtrip.py`: reproduce the simple function-call round trip against a running local server.

See `REBUILD.md` for fresh-machine steps.

## Evidence recorded

- Build and device details: `experiments/build-and-device-check-2026-12-10.md`
- Model source and integrity: `experiments/model-baseline.md`
- Inference and tool-call results: `experiments/first-inference-and-server-smoke-2026-12-10.md`
- Original source pin: `experiments/source-baseline.txt`

## Reproducibility levels

1. **Input reproducibility:** source commit, model bytes and prompts are pinned. Achieved for the current run.
2. **Build reproducibility:** build flags and tool versions are recorded; a clean rebuild on the same machine has not yet been independently demonstrated from this repository package.
3. **Execution reproducibility:** smoke-test scripts are being added; one local run passed.
4. **Cross-machine reproducibility:** not yet demonstrated. GPU drivers, compiler versions, Vulkan implementations, memory and CPU/GPU architecture may change performance and sometimes numerical output.
5. **Scientific repeatability:** no repeated performance trials or independent machine replication yet.

Do not describe the experiment as fully reproducible until a clean rebuild from only the tracked instructions and pinned inputs succeeds on a clean environment.
