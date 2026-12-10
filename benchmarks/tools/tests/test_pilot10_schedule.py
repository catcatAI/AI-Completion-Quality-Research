"""Unit tests for pilot10_schedule.py; run with python -m unittest discover -s benchmarks/tools/tests."""
from __future__ import annotations

import importlib.util
import os
import stat
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "pilot10_schedule.py"
SPEC = importlib.util.spec_from_file_location("pilot10_schedule", MODULE_PATH)
schedule_module = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(schedule_module)


class ScheduleTests(unittest.TestCase):
    def test_reordering_input_does_not_change_block_assignment(self):
        ids = ["K8P1::repeat-0001", "Q7M4::repeat-0001", "T5R1::repeat-0001", "L2V9::repeat-0001"]
        first = schedule_module.build_schedule(ids, "order-seed", "sampling-seed")
        second = schedule_module.build_schedule(list(reversed(ids)), "order-seed", "sampling-seed")
        self.assertEqual(first, second)

    def test_six_orders_are_balanced(self):
        ids = [f"CASE{i:02d}::repeat-0001" for i in range(60)]
        result = schedule_module.build_schedule(ids, "order-seed", "sampling-seed")
        orders = ["".join(block["arm_order"]) for block in result["blocks"]]
        counts = [orders.count(order) for order in schedule_module.PERMUTATIONS]
        self.assertEqual(counts, [10] * 6)

    def test_non_multiple_of_six_differs_by_at_most_one(self):
        ids = [f"CASE{i:02d}::repeat-0001" for i in range(17)]
        result = schedule_module.build_schedule(ids, "order-seed", "sampling-seed")
        orders = ["".join(block["arm_order"]) for block in result["blocks"]]
        counts = [orders.count(order) for order in schedule_module.PERMUTATIONS]
        self.assertLessEqual(max(counts) - min(counts), 1)

    def test_sampling_seed_is_stable_and_block_specific(self):
        a = schedule_module.derive_sampling_seed("master", "CASE-A::repeat-0001")
        self.assertEqual(a, schedule_module.derive_sampling_seed("master", "CASE-A::repeat-0001"))
        self.assertNotEqual(a, schedule_module.derive_sampling_seed("master", "CASE-B::repeat-0001"))
        self.assertGreaterEqual(a, 0)
        self.assertLess(a, 2**63)
        self.assertNotEqual(a, schedule_module.derive_sampling_seed("other", "CASE-A::repeat-0001"))

    def test_order_seed_changes_assignment_for_fixture(self):
        ids = [f"CASE{i:02d}::repeat-0001" for i in range(18)]
        first = schedule_module.build_schedule(ids, "seed-one", "sampling")
        second = schedule_module.build_schedule(ids, "seed-two", "sampling")
        self.assertNotEqual(
            [b["arm_order"] for b in first["blocks"]],
            [b["arm_order"] for b in second["blocks"]],
        )

    def test_hash_tampering_is_detected(self):
        result = schedule_module.build_schedule(["CASE::repeat-0001"], "order", "sampling")
        result["blocks"][0]["sampling_seed"] += 1
        self.assertIn("schedule_sha256 mismatch", schedule_module.validate_schedule(result))

    def test_missing_or_extra_block_is_detected(self):
        result = schedule_module.build_schedule(["A::repeat-0001", "B::repeat-0001"], "order", "sampling")
        errors = schedule_module.validate_schedule(result, ["A::repeat-0001", "C::repeat-0001"])
        self.assertIn("schedule block IDs do not exactly match requested block IDs", errors)

    def test_duplicate_block_ids_are_rejected(self):
        with self.assertRaises(ValueError):
            schedule_module.build_schedule(["A::repeat-0001", "A::repeat-0001"], "order", "sampling")

    @unittest.skipUnless(os.name == "posix", "POSIX permission semantics required")
    def test_seed_file_rejects_group_or_world_access(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "seed.txt"
            path.write_text("secret", encoding="utf-8")
            path.chmod(0o644)
            with self.assertRaises(ValueError):
                schedule_module.read_seed_file(path)
            path.chmod(0o600)
            self.assertEqual(schedule_module.read_seed_file(path), "secret")

    @unittest.skipUnless(os.name == "posix", "POSIX permission semantics required")
    def test_atomic_schedule_file_is_owner_only(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "schedule.json"
            schedule_module.atomic_write(path, b'{"ok": true}\n')
            self.assertEqual(path.read_bytes(), b'{"ok": true}\n')
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)


if __name__ == "__main__":
    unittest.main()
