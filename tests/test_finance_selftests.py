"""Runner regressions: isolation, dishonest success, failures, and time limits."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "finance_selftests", Path(__file__).resolve().parents[1] / "scripts/run_finance_selftests.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class FinanceSelftestRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.script = self.root / "skills/fake/resources/check.py"
        self.script.parent.mkdir(parents=True)
        self.report = {"total": 1, "passed": 1, "failed": 0,
                       "results": [{"case": "fixture", "pass": True}]}

    def run_script(self, code, timeout=5):
        self.script.write_text(code)
        return runner.run_suites(self.root, timeout, ("fake/resources/check.py",))

    def emit(self, report=None):
        return "print(" + repr(json.dumps(report or self.report)) + ")\n"

    def test_resources_are_copied_and_originals_not_modified(self):
        fixture = self.script.with_name("fixture.json")
        fixture.write_text("original")
        report = self.run_script(
            "from pathlib import Path\n"
            "p = Path(__file__).with_name('fixture.json')\n"
            "assert p.read_text() == 'original'\n"
            "p.write_text('changed')\n" + self.emit())
        self.assertTrue(report["ok"])
        self.assertEqual(fixture.read_text(), "original")

    def test_nonzero_process_is_failure_even_with_passing_json(self):
        report = self.run_script(self.emit() + "raise SystemExit(2)\n")
        self.assertFalse(report["ok"])
        self.assertEqual(report["suites"][0]["exit_code"], 2)

    def test_failing_check_is_failure_even_with_zero_exit(self):
        self.report.update(passed=0, failed=1, results=[{"case": "broken", "pass": False}])
        report = self.run_script(self.emit())
        self.assertFalse(report["ok"])
        self.assertEqual(report["failed_checks"], 1)

    def test_invalid_empty_and_contradictory_reports_are_rejected(self):
        for payload in [[], {}, {"total": 0, "passed": 0, "failed": 0, "results": []},
                        dict(self.report, passed=0), dict(self.report, total=True)]:
            with self.subTest(payload=payload):
                report = self.run_script(self.emit(payload) if payload else "print(" + repr(json.dumps(payload)) + ")")
                self.assertFalse(report["ok"])
                self.assertIn("error", report["suites"][0])

    def test_missing_script_and_timeout_fail(self):
        missing = runner.run_suites(self.root, scripts=("absent/resources/check.py",))
        self.assertFalse(missing["ok"])
        slow = self.run_script("import time\ntime.sleep(10)\n", timeout=0.1)
        self.assertFalse(slow["ok"])
        self.assertIn("exceeded", slow["suites"][0]["error"])
