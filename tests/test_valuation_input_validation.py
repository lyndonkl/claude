"""The valuation gate must distinguish omitted artifacts from broken supplied inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


VALIDATOR = (Path(__file__).resolve().parents[1] /
             "skills/valuation-consistency-checks/resources/validate.py")


class ValuationInputValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.capital = self.root / "capital.json"
        self.capital.write_text(json.dumps({
            "currency": "USD", "riskfree_rate": 0.03,
            "levered_beta": 1.0, "weights": {"equity": 1.0},
        }))

    def run_gate(self, *args, json_output=True):
        command = [sys.executable, str(VALIDATOR), *map(str, args)]
        if json_output:
            command.append("--json")
        return subprocess.run(command, cwd=self.root, capture_output=True, text=True)

    def assert_input_failure(self, path):
        result = self.run_gate("--capital", self.capital, "--dcf", path)
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertFalse(report["passed"])
        self.assertEqual(report["error_count"], 1)
        finding = report["findings"][0]
        self.assertEqual(finding["check"], "artifact_input")
        self.assertEqual(finding["detail"], {"artifact": "dcf", "path": str(path)})
        self.assertEqual(report["skipped"], [])
        return finding

    def test_omitted_optional_artifacts_preserve_partial_checks(self):
        result = self.run_gate("--capital", self.capital)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["passed"])
        self.assertIn("capital_weights", {f["check"] for f in report["findings"]})
        self.assertIn("terminal_growth", {f["check"] for f in report["skipped"]})

    def test_explicit_missing_file_is_error_not_skip(self):
        self.assert_input_failure(self.root / "misspelled-dcf.json")

    def test_explicit_directory_is_read_error(self):
        self.assert_input_failure(self.root)

    def test_invalid_json_encoding_and_top_level_shapes_are_errors(self):
        for content in (b'{broken', b'\xff', b'null', b'[]', b'123', b'"USD"'):
            with self.subTest(content=content):
                path = self.root / "dcf.json"
                path.write_bytes(content)
                self.assert_input_failure(path)

    def test_nonfinite_json_numbers_are_rejected_at_any_depth(self):
        for number in ("NaN", "Infinity", "-Infinity", "1e999"):
            with self.subTest(number=number):
                path = self.root / "dcf.json"
                path.write_text('{"terminal": {"growth_rate": ' + number + '}}')
                self.assertIn("non-finite", self.assert_input_failure(path)["message"])

    def test_quiet_mode_still_fails_and_displays_input_error(self):
        result = self.run_gate("--dcf", self.root / "absent.json", "--quiet",
                               json_output=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("artifact_input", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_multiple_bad_inputs_report_each_failure(self):
        result = self.run_gate("--dcf", self.root / "a.json",
                               "--relative", self.root / "b.json")
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report["error_count"], 2)
        self.assertEqual({f["detail"]["artifact"] for f in report["findings"]},
                         {"dcf", "relative"})

    def test_empty_explicit_path_is_error(self):
        result = self.run_gate("--dcf", "")
        self.assertEqual(result.returncode, 1)
        self.assertFalse(json.loads(result.stdout)["passed"])
