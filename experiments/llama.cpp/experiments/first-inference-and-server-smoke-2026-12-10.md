# First Vulkan inference and server smoke tests

Date: 2026-12-10
Status: CLI inference, HTTP health/chat, CLI wrapper, server wrapper, and one tool-call round trip passed. This is a smoke test, not a performance benchmark.

## Fixed environment
- llama.cpp commit: e571a692a21a9588bbd591c1f730f77cb2d8e963
- Build: Release, GGML_VULKAN=ON, GGML_NATIVE=ON
- GPU: Intel Arc B570, Vulkan0
- Model: Qwen/Qwen3-4B-GGUF, Q4_K_M
- Local model SHA-256: 7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5
- Context: 1,024 tokens for first direct CLI smoke test
- CPU threads: 1
- Requested GPU layers: 99
- Sampling: temperature 0.7, top-p 0.8, top-k 20, min-p 0, presence penalty 1.5
- Qwen3 non-thinking marker: /no_think

## Test A — CLI content generation

Prompt: request exactly `LOCAL_GPU_OK`, with `/no_think`.

Observed:
- Exit code: 0
- Parsed assistant content: `LOCAL_GPU_OK`
- Prompt evaluation: 28 tokens, 118.476 ms, 236.33 tokens/s
- Generation: 8 tokens, 237.542 ms, 29.47 tokens/s
- All model layers (0–35) assigned to Vulkan0.
- Vulkan model buffer: 2,375.91 MiB
- Vulkan KV buffer: 144.00 MiB
- Vulkan compute buffer: 20.75 MiB
- Host model buffer: approximately 304 MiB

These rates are from one short run only; they are not stable benchmark estimates and must not be compared with other backends or models without controlled repetitions.

## Test B — standalone HTTP server

- Started `llama-server` on `127.0.0.1:18080`.
- Web UI disabled; an ephemeral API key was generated for the test and not persisted.
- `GET /health` returned `{"status":"ok"}`.
- `POST /v1/chat/completions` returned assistant content `LOCAL_SERVER_OK`.
- Finish reason: stop.
- Usage: 19 prompt tokens, 8 completion tokens, 27 total tokens.
- Server process was terminated after the test.

## Test C — tool-call round trip

- Started server on `127.0.0.1:18082`, with loopback binding, Web UI disabled and ephemeral API key.
- Model emitted a function call to `add_numbers` with arguments `{"a":19,"b":23}`.
- Test harness executed the function and returned `42` as a tool message.
- Model consumed the tool result and replied: `The result of calculating $ 19 + 23 $ is **42**.`
- Finish reason: stop.
- Server process was terminated after the test.

This confirms one simple OpenAI-compatible tool-call exchange. It does not establish general agent reliability, complex tool orchestration or arbitrary schema compatibility.

## Test D — local launcher wrappers

### CLI wrapper
- Initial subprocess wrapper did not emit output to a redirected file with default I/O handling.
- Added `--simple-io` to `scripts/run-cli.sh`.
- Re-tested with the same Qwen3-4B model; it printed `CLI_WRAPPER_OK` and exited 0.
- Default wrapper settings: one CPU thread, 4K context, request 99 GPU layers.

### Server wrapper
- `scripts/run-server-local.sh` now requires `LLAMA_API_KEY`, defaults to loopback, disables the Web UI and uses one CPU thread / 4K context.
- Wrapper test on `127.0.0.1:18083`: health returned `{"status":"ok"}`; chat returned `WRAPPER_OK`.
- Ephemeral API key was not persisted; server process was terminated.

## Non-fatal template-parser warning

The verbose CLI log recorded:
`compare_reasoning_scope: Template application failed`
with the underlying error:
`Callee is not a function: got Undefined (hint: 'lstrip')`.

Source inspection shows this occurs during llama.cpp's automatic differential analysis of whether reasoning content is scoped differently for normal assistant text versus assistant tool calls. The probe is documented in `docs/autoparser.md` and is separate from the actual user request. The normal text-generation smoke test and the real tool-call round trip both passed despite this warning.

Interpretation:
- Do not classify this as a failed model load or failed inference.
- Do retain it as a compatibility warning for template auto-analysis.
- Actual tool-call success was observed for one simple function schema; broader tool/template coverage remains untested.

## Resource and safety conditions
- A separate CPU training process remained active during these tests. It was not stopped or modified.
- Inference used one CPU thread and low process priority.
- Server tests bound only to loopback (127.0.0.1), used ephemeral API keys, disabled the built-in Web UI and terminated the server afterward.
- Current build lacks OpenSSL development files; HTTPS is not enabled. Do not expose this server beyond loopback.

## Remaining unknowns
- Stable throughput and latency across repeated trials.
- CPU-only vs Vulkan speed and energy comparisons.
- Long-context memory use (4K/8K/16K/32K).
- Partial GPU offload behavior and fallback under VRAM pressure.
- Long-running server stability, concurrent clients and streaming behavior.
- More complex tool schemas, multi-step tool chains and reasoning-mode variations.
- Cross-model and cross-quantization compatibility.
