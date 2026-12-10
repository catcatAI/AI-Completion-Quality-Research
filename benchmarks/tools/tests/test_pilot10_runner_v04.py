"""Runner 0.4 preflight tests; no model/API requests."""
import hashlib, importlib.util, json, tempfile, unittest
from pathlib import Path
HERE = Path(__file__).resolve()
RUNNER_PATH = HERE.parents[1] / "pilot10_runner_v04.py"
spec = importlib.util.spec_from_file_location("pilot10_runner_v04", RUNNER_PATH)
runner = importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)

class PreflightTests(unittest.TestCase):
    def test_block_ids_stable_under_case_reordering(self):
        self.assertEqual(runner.expected_blocks(["B","A"],2), runner.expected_blocks(["A","B"],2))
    def test_duplicate_and_unsafe_case_ids_rejected(self):
        for cases in (["A","A"], ["../A"]):
            with self.assertRaises(ValueError): runner.expected_blocks(cases,1)
    def test_required_identity_fields_fail_closed(self):
        errors = runner.config_errors({}, ["CASE"])
        for field in ("model_artifact_sha256","runtime_build_id","tokenizer_template_id"):
            self.assertTrue(any(field in e for e in errors))
    def test_exact_prompt_and_case_hash_maps_required(self):
        cfg = {"model_id":"m","model_artifact_sha256":"a"*64,"runtime_build_id":"r",
               "tokenizer_template_id":"t","thinking_mode":"off",
               "request_settings":{"temperature":0.2,"top_p":0.8,"top_k":20,"max_tokens":100},
               "common_suffix":"","prompt_sha256":{"A":None,"B":"b","C":"c"},
               "task_packet_sha256":{"OTHER":"x"}}
        errors = runner.config_errors(cfg,["CASE"])
        self.assertTrue(any("exactly requested cases" in e for e in errors))
    def test_schedule_rejects_missing_or_extra_blocks(self):
        s = runner.schedule_module()
        value = s.build_schedule(["A::repeat-0001","B::repeat-0001"],"o","s")
        errors = s.validate_schedule(value,["A::repeat-0001","C::repeat-0001"])
        self.assertTrue(any("exactly match" in e for e in errors))
    def test_schedule_hash_tampering_detected(self):
        s = runner.schedule_module()
        value = s.build_schedule(["A::repeat-0001"],"o","s")
        value["blocks"][0]["sampling_seed"] += 1
        self.assertIn("schedule_sha256 mismatch",s.validate_schedule(value))
    def test_atomic_report_write(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"report.json"; runner.atomic_write(path,b'{"ok":true}')
            self.assertEqual(json.loads(path.read_text()),{"ok":True})

if __name__ == "__main__": unittest.main()
