#!/usr/bin/env python3
"""Reproduce one simple OpenAI-compatible tool-call round trip."""
import json
import os
import urllib.request

base = os.environ.get("LLAMA_BASE_URL", "http://127.0.0.1:8080").rstrip("/")
key = os.environ.get("LLAMA_API_KEY")
if not key:
    raise SystemExit("Set LLAMA_API_KEY in the environment before running this test.")

headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
tools = [{
    "type": "function",
    "function": {
        "name": "add_numbers",
        "description": "Add two integers and return the sum.",
        "parameters": {
            "type": "object",
            "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
            "required": ["a", "b"],
            "additionalProperties": False,
        },
    },
}]
messages = [
    {"role": "system", "content": "Use the add_numbers function for arithmetic, then report its returned result."},
    {"role": "user", "content": "Calculate 19 + 23 by calling add_numbers. /no_think"},
]

def post(payload):
    req = urllib.request.Request(
        base + "/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        return json.loads(response.read())

first = post({
    "model": "Qwen3-4B",
    "messages": messages,
    "tools": tools,
    "tool_choice": "required",
    "max_tokens": 128,
    "temperature": 0.7,
    "top_p": 0.8,
    "top_k": 20,
    "presence_penalty": 1.5,
    "stream": False,
})
assistant = first["choices"][0]["message"]
calls = assistant.get("tool_calls") or []
if not calls:
    raise RuntimeError(f"Model did not call a tool: {assistant!r}")
call = calls[0]
if call["function"]["name"] != "add_numbers":
    raise RuntimeError(f"Unexpected tool: {call['function']['name']}")
args = json.loads(call["function"]["arguments"])
if set(args) != {"a", "b"} or args != {"a": 19, "b": 23}:
    raise RuntimeError(f"Unexpected arguments: {args!r}")
result = args["a"] + args["b"]
messages.extend([
    {"role": "assistant", "content": assistant.get("content"), "tool_calls": calls},
    {"role": "tool", "tool_call_id": call["id"], "content": str(result)},
])
second = post({
    "model": "Qwen3-4B",
    "messages": messages,
    "max_tokens": 64,
    "temperature": 0.7,
    "top_p": 0.8,
    "top_k": 20,
    "presence_penalty": 1.5,
    "stream": False,
})
final = second["choices"][0]["message"].get("content") or ""
print("Tool call:", call["function"]["name"], args)
print("Harness result:", result)
print("Model final:", final)
if "42" not in final:
    raise RuntimeError("Final model answer did not contain 42.")
print("TOOL_ROUNDTRIP_OK")
