# 2026-12-10 — llama.cpp local Vulkan experiment: reproducibility package

## Purpose
The llama.cpp experiment was created outside Unified-AI-Project to provide a local inference backend for controlled AI completion-quality experiments. This record makes the environment recoverable after an OS reinstall or hardware replacement rather than leaving the implementation only on one workstation.

## Research repository contents
- `experiments/llama.cpp/README.md`: package overview and current status.
- `experiments/llama.cpp/REBUILD.md`: fresh Ubuntu 24.04-compatible machine rebuild instructions.
- `experiments/llama.cpp/scripts/`: source pinning, portable Vulkan build, model download/hash verification, CLI/server launchers, smoke tests and GPU checks.
- `experiments/llama.cpp/experiments/`: source/model/toolchain lock records, build/device evidence, inference evidence, and a repeatable tool-call test harness.

## Pinned inputs
- llama.cpp commit: `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Model repository: `Qwen/Qwen3-4B-GGUF`.
- Model repository revision: `bc640142c66e1fdd12af0bd68f40445458f3869b`.
- Model file: `Qwen3-4B-Q4_K_M.gguf`.
- Model size: 2,497,280,256 bytes.
- Model SHA-256: `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.

Model weights, upstream source checkout, compiler outputs, local package payloads and raw machine logs are not committed. They are reproducible inputs/outputs and are excluded by .gitignore; the source revision, model revision, size, SHA-256, package versions and rebuild scripts are preserved.

## Observed machine and test evidence
- Linux Mint 22.3 Zena, Ubuntu 24.04 base, kernel 7.0.0-44-generic.
- Intel Core i5-12400F, 16 GiB RAM, Intel Arc B570.
- Mesa Vulkan driver 25.2.8; Vulkan instance 1.3.275.
- Release build, Vulkan backend, host-specific original build used `GGML_NATIVE=ON`, one Ninja job.
- All 36 transformer layers were assigned to Vulkan0 in the first inference test.
- CLI generation, local HTTP health/chat, launcher wrappers and one simple function tool-call round trip passed.
- The repeatable smoke-test script was subsequently run and exited 0; both CLI and HTTP markers were found.
- The repeatable Python tool-call harness was run against a fresh local server and exited 0; it observed `add_numbers(19,23)`, returned 42, and the model's final answer contained 42.

## Important corrections and boundaries
- The model repository revision is pinned; the download script does not follow a moving `main` branch.
- A prior local model note contained a machine-specific M.2 mount UUID. That identifier was removed from the publishable copy.
- A prior build note exposed a host label. It was removed; hardware/software facts remain.
- The portable build script defaults `GGML_NATIVE=OFF`; the original measured build used `ON`. These are distinct build configurations and must not be silently conflated.
- The current build did not include OpenSSL development files; the server test is HTTP-only and loopback-bound.
- One non-fatal Jinja reasoning-scope auto-analysis warning was observed; it did not prevent the tested text generation or simple tool-call round trip.
- The smoke tests are functional checks, not stable performance benchmarks.
- No clean rebuild from a fresh OS or second computer has yet been performed. Cross-machine reproducibility is therefore a documented procedure, not a demonstrated result.

## Next validation gate
1. Clone the research repository on a clean Ubuntu 24.04-compatible environment.
2. Follow `experiments/llama.cpp/REBUILD.md` without copying build artifacts from the original machine.
3. Rebuild the pinned source and download the pinned model.
4. Run CLI/HTTP smoke tests and tool-call round trip.
5. Compare actual package versions, GPU driver, model SHA, source commit, exit codes and outputs.
6. Only then mark cross-machine reproduction as demonstrated.

## Research significance
This is an enabling experiment environment, not a result about AI completion quality. It allows later model/prompt/tool comparisons to pin the inference engine and model inputs, reducing uncontrolled changes in the execution substrate.

- 再新增 `scripts/run-tool-call-test.sh`，把臨時 API key 產生、loopback server 啟動、health 等待、Python 工具呼叫往返及結束清理整合成單一命令；在原機實際執行通過，且確認測試埠在結束後釋放。
