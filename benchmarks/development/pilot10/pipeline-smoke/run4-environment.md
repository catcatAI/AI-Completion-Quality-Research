# Run 4 local environment supplement

- Linked run manifest: [run4-manifest.json](run4-manifest.json)
- Scope: environment details for the Q7M4 Run 4 smoke block only.
- This file supplements the runner-generated manifest; it does not modify that manifest.

## Model and server

- Model: Qwen3-4B Q4_K_M.
- Model file: `Qwen3-4B-Q4_K_M.gguf`.
- Model SHA-256: `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.
- llama.cpp server build: 1.1.1-dev, commit `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Server executable used: `/home/cxuo/文件/AI-Experiments/llama.cpp-lab/build/vulkan/bin/llama-server`.
- Endpoint: `http://127.0.0.1:18085`.
- Bind: loopback only.
- UI: disabled.
- Server flags: `-ngl 99 -t 1 -c 8192 --parallel 1`.
- API key: none for this smoke run. The server was bound to loopback; this is not the recommended formal-run configuration.
- Qwen3 thinking mode: disabled per request parameter `chat_template_kwargs: {"enable_thinking": false}`.

## Host

- OS: Linux Mint 22.3 Zena / Ubuntu 24.04 base.
- Kernel: 7.0.0-44-generic.
- CPU: Intel Core i5-12400F, 6 cores / 12 threads.
- RAM: 16 GiB.
- GPU: Intel Arc B570.
- Mesa: 25.2.8.
- Vulkan: 1.3.275.

## Concurrent-process caveat

During the smoke period, a second `llama-server` process was observed on port 18086, using the same model path and an API key. It was not launched or controlled as part of this run. Its resource use may have affected elapsed times. The second process was not stopped or modified. Therefore, timing data in the Run 4 manifest is descriptive only and should not be used for performance comparison.

The Run 4 server on port 18085 was stopped after the smoke test. The separate process on port 18086 was left untouched.

## Reproducibility limits

- Same-machine local run only.
- No second-machine or clean-OS replication.
- No controlled isolation from the concurrent server.
- No independent evaluator or scoring.
- No claim of benchmark validity or general model performance.
