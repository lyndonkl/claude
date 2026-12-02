"""IRR reporting must not reverse the cash-flow stream's NPV decision."""
import importlib.util
from pathlib import Path
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] /
          "skills/project-investment-analysis/resources/project.py")
spec = importlib.util.spec_from_file_location("project_irr_under_test", SCRIPT)
project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(project)


class ProjectIRRTests(unittest.TestCase):
    def check_decision(self, flows, hurdle, expected):
        result = project.irr({"cash_flows": flows, "hurdle_rate": hurdle})
        direct = project.npv({"cash_flows": flows, "discount_rate": hurdle})
        self.assertEqual(result["decision"], expected)
        self.assertEqual(result["decision"], direct["decision"])
        self.assertAlmostEqual(result["npv_at_hurdle_rate"], direct["total_npv"])
        return result

    def test_borrowing_stream_uses_npv_in_both_directions(self):
        for hurdle, expected in ((0.05, "reject"), (0.15, "accept")):
            with self.subTest(hurdle=hurdle):
                result = self.check_decision([100, -110], hurdle, expected)
                self.assertEqual(result["sign_changes"], 1)
                self.assertFalse(result["conventional"])
                self.assertFalse(result["reliable"])
                self.assertAlmostEqual(result["irr"], 0.1)
                self.assertIn("borrowing-style", result["note"])

    def test_investment_stream_remains_reliable(self):
        for hurdle, expected in ((0.05, "accept"), (0.15, "reject")):
            with self.subTest(hurdle=hurdle):
                result = self.check_decision([-100, 110], hurdle, expected)
                self.assertTrue(result["conventional"])
                self.assertTrue(result["reliable"])

    def test_leading_zero_does_not_change_flow_direction(self):
        for flows, reliable, expected in (([0, 100, -110], False, "reject"),
                                          ([0, -100, 110], True, "accept")):
            with self.subTest(flows=flows):
                result = self.check_decision(flows, 0.05, expected)
                self.assertEqual(result["reliable"], reliable)

    def test_root_rounding_never_overrides_computed_npv(self):
        for flows in ([-100, 110], [100, -110]):
            with self.subTest(flows=flows):
                result = project.irr({"cash_flows": flows, "hurdle_rate": 0.1})
                expected = "accept" if result["npv_at_hurdle_rate"] > 0 else "reject"
                self.assertEqual(result["decision"], expected)

    def test_nonconventional_multiple_roots_still_use_npv(self):
        result = self.check_decision([-1000, 800, 1000, 1300, -2200], 0.12, "accept")
        self.assertGreater(len(result["roots"]), 1)
        self.assertFalse(result["reliable"])
        self.assertIsNone(result["irr"])
