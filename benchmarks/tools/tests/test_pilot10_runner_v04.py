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


class PreflightEndToEndTests(unittest.TestCase):
    def _fixture(self, root):
        repo = root / "repo"
        (repo/"benchmarks/frozen").mkdir(parents=True)
        (repo/"benchmarks/development/pilot10/task-packets").mkdir(parents=True)
        b = repo/"benchmarks/frozen/ACQJ_PILOT_10_B_ARM_GENERIC_0.1.md"
        c = repo/"benchmarks/frozen/ACQJ_PILOT_10_C_ARM_PEP_0.1.1-draft.md"
        b.write_text("header\\n---BEGIN B-ARM PROMPT---\\nB prompt\\n---END B-ARM PROMPT---\\n", encoding="utf-8")
        c.write_text("header\\n---BEGIN C-ARM PROMPT---\\nC prompt\\n---END C-ARM PROMPT---\\n", encoding="utf-8")
        packet = repo/"benchmarks/development/pilot10/task-packets/CASE.md"
        packet.write_text("Build a small CLI utility.\\n", encoding="utf-8")
        schedule = runner.schedule_module().build_schedule(["CASE::repeat-0001"], "order", "sampling")
        schedule_path = root/"schedule.json"
        schedule_path.write_text(json.dumps(schedule), encoding="utf-8")
        b_body = runner.prompt_body(b, *runner.B_MARKERS)
        c_body = runner.prompt_body(c, *runner.C_MARKERS)
        cfg = {
            "model_id": "fixture-model",
            "model_artifact_sha256": "a"*64,
            "runtime_build_id": "fixture-runtime",
            "tokenizer_template_id": "fixture-template",
            "thinking_mode": "off",
            "request_settings": {"temperature": 0.2, "top_p": 0.8, "top_k": 20, "max_tokens": 128},
            "common_suffix": "",
            "prompt_sha256": {"A": None, "B": runner.sha256(b_body), "C": runner.sha256(c_body)},
            "task_packet_sha256": {"CASE": runner.sha256(packet.read_bytes())},
        }
        config_path = root/"frozen.json"
        config_path.write_text(json.dumps(cfg), encoding="utf-8")
        return repo, schedule_path, config_path, packet

    def test_complete_preflight_passes_without_execution(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo, schedule, config, packet = self._fixture(root)
            report = runner.preflight(repo, ["CASE"], 1, schedule, config, root/"new-output")
            self.assertEqual(report["status"], "pass", report["errors"])
            self.assertFalse(report["execution_performed"])
            self.assertEqual(set(report["assembled_input_sha256_by_case_and_arm"]["CASE"]), {"A","B","C"})

    def test_packet_drift_fails_preflight(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo, schedule, config, packet = self._fixture(root)
            packet.write_text("Changed after freeze.\\n", encoding="utf-8")
            report = runner.preflight(repo, ["CASE"], 1, schedule, config, root/"new-output")
            self.assertEqual(report["status"], "fail")
            self.assertTrue(any("Task Packet hash mismatch" in e for e in report["errors"]))

    def test_nonempty_output_directory_fails_preflight(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo, schedule, config, packet = self._fixture(root)
            output = root/"existing-output"
            output.mkdir()
            (output/"unexpected.txt").write_text("keep", encoding="utf-8")
            report = runner.preflight(repo, ["CASE"], 1, schedule, config, output)
            self.assertEqual(report["status"], "fail")
            self.assertTrue(any("output directory must be absent or empty" in e for e in report["errors"]))



if __name__ == "__main__": unittest.main()
