#!/usr/bin/env python3
"""Deterministic, balanced A/B/C arm-order schedule for PILOT-10.

This utility creates a schedule before model execution. It does not call a model,
read task packets, or claim that an experiment is preregistered or blinded.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import random
import stat
import sys
import tempfile
from pathlib import Path
from typing import Any

ARMS = ("A", "B", "C")
PERMUTATIONS = tuple("".join(p) for p in itertools.permutations(ARMS))
SCHEMA_VERSION = "pilot10-arm-order-schedule/1"


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def derive_sampling_seed(master_seed: str, block_id: str) -> int:
    """Stable 64-bit seed; independent of input-list position and arm order."""
    material = f"pilot10-sampling-v1\0{master_seed}\0{block_id}".encode("utf-8")
    return int.from_bytes(hashlib.sha256(material).digest()[:8], "big") & ((1 << 63) - 1)


def build_schedule(block_ids: list[str], order_seed: str, sampling_seed: str) -> dict[str, Any]:
    if not block_ids:
        raise ValueError("at least one block ID is required")
    if len(set(block_ids)) != len(block_ids):
        raise ValueError("duplicate block IDs are not allowed")
    if any(not item or item.strip() != item for item in block_ids):
        raise ValueError("block IDs must be non-empty and have no surrounding whitespace")

    # Stable sort makes allocation invariant to the caller's input-list order.
    stable_ids = sorted(block_ids)
    slots = [PERMUTATIONS[i % len(PERMUTATIONS)] for i in range(len(stable_ids))]
    rng_seed = int.from_bytes(
        hashlib.sha256(f"pilot10-order-v1\0{order_seed}".encode("utf-8")).digest()[:8], "big"
    )
    random.Random(rng_seed).shuffle(slots)

    blocks = []
    for block_id, order in zip(stable_ids, slots):
        blocks.append({
            "block_id": block_id,
            "arm_order": list(order),
            "sampling_seed": derive_sampling_seed(sampling_seed, block_id),
        })

    payload: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "arms": list(ARMS),
        "permitted_orders": list(PERMUTATIONS),
        "order_seed_commitment": sha256_bytes(order_seed.encode("utf-8")),
        "sampling_seed_commitment": sha256_bytes(sampling_seed.encode("utf-8")),
        "allocation_method": (
            "Sort stable block IDs; create a cyclic pool of the six A/B/C permutations "
            "(counts differ by at most one); deterministically shuffle the pool using "
            "SHA-256-derived order seed; assign by sorted block ID."
        ),
        "sampling_seed_method": "first 8 bytes of SHA-256('pilot10-sampling-v1\\0' + master_sampling_seed + '\\0' + block_id), big-endian, masked to 63 bits",
        "blocks": blocks,
    }
    payload["schedule_sha256"] = sha256_bytes(canonical_bytes(payload))
    return payload


def validate_schedule(schedule: dict[str, Any], expected_block_ids: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    if schedule.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported schema_version")
    if schedule.get("arms") != list(ARMS):
        errors.append("arms must be exactly A, B, C")
    if schedule.get("permitted_orders") != list(PERMUTATIONS):
        errors.append("permitted_orders does not match all six permutations")

    blocks = schedule.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        errors.append("blocks must be a non-empty list")
        blocks = []

    ids = [b.get("block_id") for b in blocks if isinstance(b, dict)]
    if len(ids) != len(blocks):
        errors.append("each block must be an object")
    if len(ids) != len(set(ids)):
        errors.append("duplicate block IDs")
    if expected_block_ids is not None and set(ids) != set(expected_block_ids):
        errors.append("schedule block IDs do not exactly match requested block IDs")

    orders = []
    for block in blocks:
        if not isinstance(block, dict):
            continue
        order = block.get("arm_order")
        if not isinstance(order, list) or len(order) != 3 or set(order) != set(ARMS):
            errors.append(f"invalid arm_order for block {block.get('block_id')}")
        else:
            orders.append("".join(order))
        seed = block.get("sampling_seed")
        if not isinstance(seed, int) or seed < 0 or seed >= 2**63:
            errors.append(f"invalid sampling_seed for block {block.get('block_id')}")

    counts = {order: orders.count(order) for order in PERMUTATIONS}
    if counts and max(counts.values()) - min(counts.values()) > 1:
        errors.append("arm-order allocation is not balanced within one")

    claimed_hash = schedule.get("schedule_sha256")
    unhashed = dict(schedule)
    unhashed.pop("schedule_sha256", None)
    actual_hash = sha256_bytes(canonical_bytes(unhashed))
    if claimed_hash != actual_hash:
        errors.append("schedule_sha256 mismatch")
    return errors


def read_seed_file(path: Path) -> str:
    if not path.is_file():
        raise ValueError(f"seed file does not exist: {path}")
    if os.name == "posix":
        mode = stat.S_IMODE(path.stat().st_mode)
        if mode & 0o077:
            raise ValueError(f"seed file permissions must be owner-only (0600 or stricter): {path}")
    value = path.read_text(encoding="utf-8").strip()
    if not value:
        raise ValueError(f"seed file is empty: {path}")
    return value


def atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    temp = Path(temp_name)
    try:
        if os.name == "posix":
            os.fchmod(fd, 0o600)
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
        if os.name == "posix":
            os.chmod(path, 0o600)
    except Exception:
        try:
            temp.unlink(missing_ok=True)
        finally:
            raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    generate = sub.add_parser("generate", help="generate a balanced schedule")
    generate.add_argument("--case", nargs="+", required=True)
    generate.add_argument("--repeat", type=int, default=1)
    generate.add_argument("--order-seed-file", type=Path, required=True)
    generate.add_argument("--sampling-seed-file", type=Path, required=True)
    generate.add_argument("--output", type=Path, required=True)

    verify = sub.add_parser("verify", help="verify schedule integrity and optional expected blocks")
    verify.add_argument("--schedule", type=Path, required=True)
    verify.add_argument("--case", nargs="*", default=None)
    verify.add_argument("--repeat", type=int, default=1)

    args = parser.parse_args(argv)
    if args.repeat < 1:
        parser.error("--repeat must be >= 1")

    if args.command == "generate":
        block_ids = [
            f"{case_id}::repeat-{repeat_index:04d}"
            for case_id in args.case
            for repeat_index in range(1, args.repeat + 1)
        ]
        try:
            schedule = build_schedule(block_ids, read_seed_file(args.order_seed_file), read_seed_file(args.sampling_seed_file))
        except ValueError as exc:
            parser.error(str(exc))
        errors = validate_schedule(schedule, block_ids)
        if errors:
            print(json.dumps({"valid": False, "errors": errors}), file=sys.stderr)
            return 2
        atomic_write(args.output, json.dumps(schedule, ensure_ascii=False, indent=2).encode("utf-8") + b"\n")
        print(json.dumps({
            "valid": True,
            "blocks": len(block_ids),
            "schedule_sha256": schedule["schedule_sha256"],
            "output": str(args.output),
        }, ensure_ascii=False))
        return 0

    schedule = json.loads(args.schedule.read_text(encoding="utf-8"))
    expected = None
    if args.case is not None:
        expected = [
            f"{case_id}::repeat-{repeat_index:04d}"
            for case_id in args.case
            for repeat_index in range(1, args.repeat + 1)
        ]
    errors = validate_schedule(schedule, expected)
    print(json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False))
    return 0 if not errors else 2


if __name__ == "__main__":
    raise SystemExit(main())
