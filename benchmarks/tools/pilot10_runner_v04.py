#!/usr/bin/env python3
"""PILOT-10 runner 0.4 preflight-only gate; no model requests are sent."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, platform, sys, tempfile
from pathlib import Path
from typing import Any

RUNNER_VERSION = "0.4.0-preflight"
ARMS = ("A", "B", "C")
SCHEDULE_PATH = Path(__file__).with_name("pilot10_schedule.py")
B_MARKERS = ("---BEGIN B-ARM PROMPT---", "---END B-ARM PROMPT---")
C_MARKERS = ("---BEGIN C-ARM PROMPT---", "---END C-ARM PROMPT---")

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()

def schedule_module():
    spec = importlib.util.spec_from_file_location("pilot10_schedule", SCHEDULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {SCHEDULE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def expected_blocks(cases: list[str], repeats: int) -> list[str]:
    if repeats < 1 or not cases or len(set(cases)) != len(cases):
        raise ValueError("repeat must be positive and case IDs must be non-empty and unique")
    if any(not x or x.strip() != x or "/" in x or "\\" in x for x in cases):
        raise ValueError("case IDs must be path-safe identifiers")
    return [f"{case}::repeat-{i:04d}" for case in sorted(cases) for i in range(1, repeats + 1)]

def read_object(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value

def prompt_body(path: Path, start_marker: str, end_marker: str) -> bytes:
    text = path.read_text(encoding="utf-8")
    start = text.index(start_marker) + len(start_marker)
    if text[start:start+1] == "\n":
        start += 1
    end = text.index(end_marker, start)
    body = text[start:end]
    if not body.endswith("\n"):
        body += "\n"
    return body.encode("utf-8")

def config_errors(cfg: dict, cases: list[str]) -> list[str]:
    errors = []
    required = ("model_id", "model_artifact_sha256", "runtime_build_id",
                "tokenizer_template_id", "thinking_mode", "request_settings",
                "common_suffix", "prompt_sha256", "task_packet_sha256")
    for key in required:
        # An empty common suffix is a valid frozen choice; identity fields are not.
        if key not in cfg or cfg[key] is None or (key != "common_suffix" and cfg[key] == ""):
            errors.append(f"frozen config missing required field: {key}")
    if cfg.get("thinking_mode") not in ("off", "on", "server-default"):
        errors.append("thinking_mode must be off, on, or server-default")
    settings = cfg.get("request_settings")
    if not isinstance(settings, dict):
        errors.append("request_settings must be an object")
    else:
        for key in ("temperature", "top_p", "top_k", "max_tokens"):
            if key not in settings:
                errors.append(f"request_settings missing {key}")
    for key in ("prompt_sha256", "task_packet_sha256"):
        if not isinstance(cfg.get(key), dict):
            errors.append(f"{key} must be an object")
    if isinstance(cfg.get("prompt_sha256"), dict) and set(cfg["prompt_sha256"]) != set(ARMS):
        errors.append("prompt_sha256 must contain exactly A, B, C")
    if isinstance(cfg.get("task_packet_sha256"), dict) and set(cfg["task_packet_sha256"]) != set(cases):
        errors.append("task_packet_sha256 must contain exactly requested cases")
    digest = cfg.get("model_artifact_sha256")
    if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest.lower()):
        errors.append("model_artifact_sha256 must be a 64-character SHA-256 digest")
    return errors

def atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name+".", suffix=".tmp", dir=path.parent)
    try:
        if os.name == "posix":
            os.fchmod(fd, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(tmp, path)
        if os.name == "posix":
            os.chmod(path, 0o600)
    except Exception:
        try: os.unlink(tmp)
        except FileNotFoundError: pass
        raise

def preflight(repo_root: Path, cases: list[str], repeats: int, schedule_path: Path,
              config_path: Path, output_dir: Path) -> dict:
    errors = []
    repo = repo_root.resolve()
    try:
        blocks = expected_blocks(cases, repeats)
    except ValueError as exc:
        blocks = []; errors.append(str(exc))
    try:
        schedule = read_object(schedule_path)
        errors.extend(schedule_module().validate_schedule(schedule, blocks))
    except Exception as exc:
        schedule = {}; errors.append(f"schedule unreadable: {type(exc).__name__}: {exc}")
    try:
        cfg = read_object(config_path)
        errors.extend(config_errors(cfg, cases))
    except Exception as exc:
        cfg = {}; errors.append(f"frozen config unreadable: {type(exc).__name__}: {exc}")

    prompts = {"A": b"", "B": b"", "C": b""}
    paths = {
        "B": (repo/"benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md", B_MARKERS),
        "C": (repo/"benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md", C_MARKERS),
    }
    for arm, (path, markers) in paths.items():
        try: prompts[arm] = prompt_body(path, *markers)
        except Exception as exc: errors.append(f"{arm} prompt unavailable: {type(exc).__name__}: {exc}")
    prompt_hashes = {a: sha256(b) if b else None for a,b in prompts.items()}
    if isinstance(cfg.get("prompt_sha256"), dict):
        for arm in ARMS:
            if cfg["prompt_sha256"].get(arm) != prompt_hashes[arm]:
                errors.append(f"{arm} prompt hash mismatch")

    packets = {}
    for case in cases:
        path = repo/f"benchmarks/development/pilot10/task-packets/{case}.md"
        try:
            raw = path.read_bytes()
            text = raw.decode("utf-8").lower()
            for forbidden in ("scoring key", "stratum:", "domain:", "source case:"):
                if forbidden in text: errors.append(f"evaluator metadata leakage in {case}: {forbidden}")
            digest = sha256(raw)
            packets[case] = {"path": str(path.relative_to(repo)), "sha256": digest, "bytes": len(raw)}
            if isinstance(cfg.get("task_packet_sha256"), dict) and cfg["task_packet_sha256"].get(case) != digest:
                errors.append(f"Task Packet hash mismatch: {case}")
        except Exception as exc: errors.append(f"Task Packet unavailable: {case}: {type(exc).__name__}: {exc}")

    suffix = cfg.get("common_suffix", "")
    if not isinstance(suffix, str):
        errors.append("common_suffix must be a string"); suffix = ""
    assembled = {}
    for case, record in packets.items():
        packet = (repo/record["path"]).read_bytes()
        assembled[case] = {}
        for arm in ARMS:
            body = packet if arm == "A" else prompts[arm].rstrip(b"\n")+b"\n\n"+packet
            assembled[case][arm] = sha256(body+suffix.encode("utf-8"))

    out = output_dir.resolve()
    if out.exists():
        try:
            if not out.is_dir() or any(out.iterdir()):
                errors.append("output directory must be absent or empty")
        except OSError as exc: errors.append(f"cannot inspect output directory: {exc}")

    report = {
        "schema_version": "pilot10-runner-preflight/1",
        "runner_version": RUNNER_VERSION,
        "runner_source_sha256": sha256(Path(__file__).read_bytes()),
        "python_version": sys.version,
        "platform": platform.platform(),
        "cases": sorted(cases), "repeat_count": repeats, "expected_block_ids": blocks,
        "schedule_sha256": schedule.get("schedule_sha256"),
        "frozen_config_sha256": sha256(canonical(cfg)) if cfg else None,
        "model_id": cfg.get("model_id"), "model_artifact_sha256": cfg.get("model_artifact_sha256"),
        "runtime_build_id": cfg.get("runtime_build_id"),
        "tokenizer_template_id": cfg.get("tokenizer_template_id"),
        "thinking_mode": cfg.get("thinking_mode"), "request_settings": cfg.get("request_settings"),
        "common_suffix_sha256": sha256(suffix.encode()),
        "prompt_sha256_actual": prompt_hashes, "task_packets": packets,
        "assembled_input_sha256_by_case_and_arm": assembled,
        "status": "pass" if not errors else "fail", "errors": errors,
        "execution_performed": False,
        "limitations": [
            "Preflight only; no model request was sent.",
            "No HTTP health/model identity check, response retention, retry or crash recovery.",
            "No blinded evaluator package or OS-account custody separation.",
            "Passing preflight is not formal-run readiness or experiment validity."
        ]
    }
    return report

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo-root", type=Path, required=True)
    p.add_argument("--case", nargs="+", required=True)
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--schedule", type=Path, required=True)
    p.add_argument("--frozen-config", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--report", type=Path, required=True)
    a = p.parse_args(argv)
    result = preflight(a.repo_root, a.case, a.repeat, a.schedule, a.frozen_config, a.output_dir)
    atomic_write(a.report, json.dumps(result, ensure_ascii=False, indent=2).encode()+b"\n")
    print(json.dumps({"status": result["status"], "errors": result["errors"],
                      "report": str(a.report), "execution_performed": False}, ensure_ascii=False))
    return 0 if result["status"] == "pass" else 2

if __name__ == "__main__":
    raise SystemExit(main())
