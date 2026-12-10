# Tool-call round-trip evidence — 2026-12-10

## Test setup

- llama.cpp commit: `e571a692a21a9588bbd591c1f730f77cb2d8e963`
- Model: Qwen3-4B Q4_K_M
- Model SHA-256: `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`
- Endpoint: local loopback HTTP, authenticated with a temporary API key
- Tool schema: `add_numbers(a: integer, b: integer) -> integer`
- Request: calculate 19 + 23 and use the supplied function.
- Sampling: temperature 0.7, top-p 0.8, top-k 20, presence penalty 1.5.
- No API key is stored in the evidence or source repository.

## Observed model tool call

The model returned a function call with:
```json
{
  "name": "add_numbers",
  "arguments": {"a": 19, "b": 23}
}
```

The test harness validated the function name and exact argument object, executed integer addition, and returned the tool result `42`.

## Observed final model response

```text
The result of calculating $ 19 + 23 $ is **42**.
```

- First response finish reason: `tool_calls`.
- Final response finish reason: `stop`.
- Final answer contained `42`.
- A repeatable harness is included at `experiments/tool_call_roundtrip.py`.

## Interpretation boundary

This establishes one successful simple function-call exchange for this model/template/build. It does not establish arbitrary JSON schema compatibility, tool selection reliability across prompts, multi-tool planning, safe tool execution, multi-step Agent reliability, or correctness of untrusted tool outputs. The harness executes only a local deterministic addition function and validates its arguments before execution.
