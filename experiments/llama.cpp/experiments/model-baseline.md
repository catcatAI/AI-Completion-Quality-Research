# Model baseline: Qwen3-4B Q4_K_M

Date: 2026-12-10
Status: downloaded, file-integrity checked, and successfully loaded for Vulkan inference.

## Hub identity
- Repository: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Pinned repository revision: `bc640142c66e1fdd12af0bd68f40445458f3869b`
- Publisher: Qwen
- Base model: Qwen/Qwen3-4B
- Model family: Qwen3, dense 4B parameter instruction model
- Quantization: Q4_K_M
- License: Apache-2.0
- Hub file: Qwen3-4B-Q4_K_M.gguf
- Hub-reported file size: 2,497,280,256 bytes

## Local copy
- Path: models/Qwen3-4B-Q4_K_M.gguf
- Resolved storage: user-configured M.2 model directory (mount path is machine-specific and intentionally not published).
- Actual size: 2,497,280,256 bytes
- GGUF header bytes: 47 47 55 46 03 00 00 00 (magic GGUF, version 3)
- Local SHA-256: 7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5
- Hub file SHA-256: 7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5
- Integrity result: exact SHA-256 match.

## Context-length source discrepancy
- The GGUF repository README's overview says 32,768 native context.
- The base model's `config.json` reports `max_position_embeddings: 40960`.
- The downloaded GGUF metadata and llama.cpp loader both report `qwen3.context_length = 40960` and `n_ctx_train = 40960`.
- For this local file, use 40,960 as the recorded model-config/GGUF metadata value; do not silently repeat the model-card overview value as if all sources agreed.
- This metadata does not by itself establish that all 40,960 tokens have equal quality or fit in available VRAM. Long-context capability and memory requirements remain untested.

## Why this is the first fixture
- 4B Q4_K_M is a moderate-sized model for the first Vulkan backend test.
- This is a controlled starter fixture, not a claim that Qwen3-4B is the best model for all completion-quality tasks.
- Use the exact same model file and inference settings across A/B/C prompt conditions.

## Suggested initial inference settings
- GPU layers: 99 (request full offload; inspect actual log to confirm)
- Initial context: 1,024 for backend smoke test; launcher default is 4,096
- Maximum generated tokens: 64 for smoke test
- Non-thinking sampling reference from model card: temperature 0.7, top-p 0.8, top-k 20, min-p 0, presence penalty 1.5.
- Record model SHA, llama.cpp commit, all parameters, elapsed time, token counts, VRAM and host RAM.

## Execution evidence
- All 36 transformer layers were assigned to Vulkan0 on Intel Arc B570.
- Vulkan model buffer: 2,375.91 MiB; KV buffer: 144 MiB; compute buffer: 20.75 MiB.
- CLI smoke prompt returned `LOCAL_GPU_OK`.
- Standalone HTTP chat returned `LOCAL_SERVER_OK`.
- One simple function-call round trip emitted `add_numbers(19,23)`, received the harness result 42, and returned a final answer containing 42.
- Detailed timings, logs and limits: `experiments/first-inference-and-server-smoke-2026-12-10.md`.

## Resource gate and limitations
- A separate CPU training process was active during tests. It was not stopped or modified.
- Tests used one CPU thread and low process priority.
- This is one model and a few smoke tests, not a benchmark or estimate of model quality.
- Do not extrapolate the simple tool-call pass to complex Agent reliability.

## Evidence boundary
- Proven: exact file size, GGUF magic/version, SHA-256 match, successful model loading, Vulkan layer assignment, one CLI generation, one server chat, and one simple tool-call round trip.
- Not yet proven: stable throughput, CPU-vs-GPU speedup, long-context quality, long-running stability, concurrent requests, broad tool-schema compatibility, or general reasoning quality.
