#!/usr/bin/env python3
"""ACQJ-PILOT-10 local A/B/C task-intake runner.

This runner captures raw inputs/outputs and creates arm-anonymized output files.
It does not score outputs or establish independent/blind evaluation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import secrets
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


B_MARKERS = ("---BEGIN B-ARM PROMPT---", "---END B-ARM PROMPT---")
C_MARKERS = ("---BEGIN C-ARM PROMPT---", "---END C-ARM PROMPT---")


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def extract_wrapped_prompt(path: Path, markers: tuple[str, str]) -> str:
    text = path.read_text(encoding="utf-8")
    start_marker, end_marker = markers
    start = text.index(start_marker) + len(start_marker)
    if text[start:start + 1] == "\n":
        start += 1
    end = text.index(end_marker, start)
    prompt = text[start:end]
    if not prompt.endswith("\n"):
        prompt += "\n"
    return prompt


def api_json(url: str, api_key: str | None, payload: dict | None = None, timeout: int = 300):
    data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    if payload is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--case", nargs="+", required=True, help="Neutral case IDs, e.g. Q7M4 L2V9")
    parser.add_argument("--arms", nargs="+", choices=["A", "B", "C"], default=["A", "B", "C"])
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--seed", type=int, default=1010)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--base-url", default="http://127.0.0.1:18085")
    parser.add_argument("--api-key-file", type=Path, default=None)
    parser.add_argument("--thinking-mode", choices=["off", "on", "server-default"], default="off")
    parser.add_argument("--model", default="Qwen3-4B")
    parser.add_argument("--model-artifact-sha256", default=None)
    parser.add_argument("--runtime-build-id", default=None, help="Runtime build / commit identifier, e.g. llama.cpp commit.")
    parser.add_argument("--max-tokens", type=int, default=3072)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.8)
    parser.add_argument("--top-k", type=int, default=20)
    parser.add_argument("--common-suffix", default="", help="Identical model-specific suffix appended to every arm, e.g. /no_think for Qwen3.")
    args = parser.parse_args()

    if args.repeat < 1:
        parser.error("--repeat must be >= 1")
    repo = args.repo_root.resolve()
    out = args.output_dir.resolve()
    custodian = out / "custodian"
    raw_dir = custodian / "raw"
    input_dir = custodian / "inputs"
    blind_dir = out / "blind"
    for directory in (raw_dir, input_dir, blind_dir):
        directory.mkdir(parents=True, exist_ok=True)

    api_key = None
    if args.api_key_file is not None:
        api_key = args.api_key_file.read_text(encoding="utf-8").strip()
        if not api_key:
            parser.error("API key file is empty")

    b_prompt_path = repo / "benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md"
    c_prompt_path = repo / "benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md"
    b_prompt = extract_wrapped_prompt(b_prompt_path, B_MARKERS)
    c_prompt = extract_wrapped_prompt(c_prompt_path, C_MARKERS)
    prompt_by_arm = {"A": "", "B": b_prompt, "C": c_prompt}
    prompt_hash_by_arm = {arm: sha256_text(prompt) if prompt else None
                          for arm, prompt in prompt_by_arm.items()}

    health = api_json(args.base_url.rstrip("/") + "/health", api_key, timeout=10)
    run_rng = random.Random(args.seed)
    manifest = {
        "runner": "ACQJ-PILOT-10 local A/B/C task-intake runner",
        "runner_version": "0.2-draft",
        "runner_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "base_url": args.base_url,
        "model_requested": args.model,
        "model_reported_by_health": health,
        "execution": {
            "thinking_mode": args.thinking_mode,
            "request_chat_template_kwargs": None if args.thinking_mode == "server-default" else {"enable_thinking": args.thinking_mode == "on"},
            "model_artifact_sha256": args.model_artifact_sha256,
            "runtime_build_id": args.runtime_build_id,
        },
        "sampling": {
            "temperature": args.temperature,
            "top_p": args.top_p,
            "top_k": args.top_k,
            "max_tokens": args.max_tokens,
            "common_suffix": args.common_suffix,
            "common_suffix_sha256": sha256_text(args.common_suffix) if args.common_suffix else None,
            "seed_policy": "same sampling seed for all arms within each case/repeat block",
        },
        "randomization": {"seed": args.seed, "method": "Python random.Random shuffle per case/repeat"},
        "prompt_sha256": prompt_hash_by_arm,
        "runs": [],
        "limitations": [
            "One local model / one machine unless explicitly repeated elsewhere.",
            "Development cases only; not a sealed test set.",
            "The runner anonymizes arm metadata but cannot guarantee perfect blinding because response style/content may reveal the arm.",
            "No automated scoring is performed.",
        ],
    }

    for case_index, case_id in enumerate(args.case):
        packet_path = repo / f"benchmarks/development/pilot10/task-packets/{case_id}.md"
        if not packet_path.is_file():
            raise FileNotFoundError(packet_path)
        task_packet = packet_path.read_text(encoding="utf-8")
        packet_hash = sha256_text(task_packet)
        lower_packet = task_packet.lower()
        for forbidden in ("scoring key", "stratum:", "domain:", "source case:"):
            if forbidden in lower_packet:
                raise ValueError(f"Evaluator metadata leakage in {packet_path}: {forbidden}")

        for repeat_index in range(args.repeat):
            block_seed = args.seed + case_index * 10000 + repeat_index
            arm_order = list(args.arms)
            run_rng.shuffle(arm_order)
            for arm_position, arm in enumerate(arm_order):
                prompt = prompt_by_arm[arm]
                assembled = task_packet if arm == "A" else prompt.rstrip() + "\n\n" + task_packet
                assembled += args.common_suffix
                input_hash = sha256_text(assembled)
                output_id = secrets.token_hex(8)
                run_id = f"{case_id}-rep{repeat_index + 1}-{arm}-{output_id}"
                payload = {
                    "model": args.model,
                    "messages": [{"role": "user", "content": assembled}],
                    "temperature": args.temperature,
                    "top_p": args.top_p,
                    "top_k": args.top_k,
                    "seed": block_seed,
                    "max_tokens": args.max_tokens,
                    "stream": False,
                }
                if args.thinking_mode != "server-default":
                    payload["chat_template_kwargs"] = {"enable_thinking": args.thinking_mode == "on"}
                request_record = {
                    "run_id": run_id,
                    "case_id": case_id,
                    "arm": arm,
                    "arm_order_position": arm_position + 1,
                    "block_seed": block_seed,
                    "task_packet_sha256": packet_hash,
                    "arm_prompt_sha256": prompt_hash_by_arm[arm],
                    "assembled_input_sha256": input_hash,
                    "common_suffix": args.common_suffix,
                    "payload": payload,
                }
                (input_dir / f"{run_id}.json").write_text(
                    json.dumps(request_record, ensure_ascii=False, indent=2), encoding="utf-8"
                )
                started = time.perf_counter()
                run_entry = {
                    "run_id": run_id,
                    "case_id": case_id,
                    "output_id": output_id,
                    "arm": arm,
                    "arm_order_position": arm_position + 1,
                    "repeat": repeat_index + 1,
                    "sampling_seed": block_seed,
                    "task_packet_sha256": packet_hash,
                    "arm_prompt_sha256": prompt_hash_by_arm[arm],
                    "assembled_input_sha256": input_hash,
                    "status": "started",
                }
                manifest["runs"].append(run_entry)
                (custodian / "run_manifest.json").write_text(
                    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
                )
                try:
                    response = api_json(
                        args.base_url.rstrip("/") + "/v1/chat/completions",
                        api_key,
                        payload=payload,
                        timeout=600,
                    )
                    elapsed = time.perf_counter() - started
                    choice = (response.get("choices") or [{}])[0]
                    message = choice.get("message") or {}
                    answer = message.get("content") or ""
                    usage = response.get("usage") or {}
                    safe_response = {
                        "id": response.get("id"),
                        "object": response.get("object"),
                        "created": response.get("created"),
                        "model": response.get("model"),
                        "choice_index": choice.get("index"),
                        "message_role": message.get("role"),
                        "assistant_content": answer,
                        "finish_reason": choice.get("finish_reason"),
                        "model_reported_by_response": response.get("model"),
                        "usage": usage,
                    }
                    raw_record = {
                        "request_metadata": request_record,
                        "response": safe_response,
                        "elapsed_seconds": elapsed,
                        "usage": usage,
                        "finish_reason": choice.get("finish_reason"),
                        "assistant_content": answer,
                    }
                    (raw_dir / f"{run_id}.json").write_text(
                        json.dumps(raw_record, ensure_ascii=False, indent=2), encoding="utf-8"
                    )
                    incomplete = (not answer.strip()) or choice.get("finish_reason") == "length"
                    blind_text = answer.rstrip()
                    if not blind_text:
                        blind_text = "[No user-facing assistant content returned; run incomplete.]"
                    (blind_dir / f"{case_id}_{output_id}.md").write_text(
                        blind_text + "\\n", encoding="utf-8"
                    )
                    run_entry.update({
                        "status": "incomplete" if incomplete else "success",
                        "elapsed_seconds": elapsed,
                        "usage": usage,
                        "finish_reason": choice.get("finish_reason"),
                        "model_reported_by_response": response.get("model"),
                        "blind_output_file": f"blind/{case_id}_{output_id}.md",
                        "raw_file": f"custodian/raw/{run_id}.json",
                    })
                except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
                    elapsed = time.perf_counter() - started
                    run_entry.update({
                        "status": "error",
                        "elapsed_seconds": elapsed,
                        "error": repr(exc),
                    })
                (custodian / "run_manifest.json").write_text(
                    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
                )
                print(json.dumps({
                    "case_id": case_id,
                    "output_id": output_id,
                    "arm_order_position": arm_position + 1,
                    "status": run_entry["status"],
                    "elapsed_seconds": run_entry.get("elapsed_seconds"),
                    "usage": run_entry.get("usage"),
                }, ensure_ascii=False), flush=True)

    successes = sum(1 for run in manifest["runs"] if run["status"] == "success")
    errors = sum(1 for run in manifest["runs"] if run["status"] == "error")
    incompletes = sum(1 for run in manifest["runs"] if run["status"] == "incomplete")
    manifest["summary"] = {"successes": successes, "incomplete": incompletes, "errors": errors, "total": len(manifest["runs"])}
    (custodian / "run_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 1 if errors or incompletes else 0


if __name__ == "__main__":
    raise SystemExit(main())
