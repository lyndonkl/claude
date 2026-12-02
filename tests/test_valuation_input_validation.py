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


class ValuationStageConstraintTests(unittest.TestCase):
    setUp = ValuationInputValidationTests.setUp
    run_gate = ValuationInputValidationTests.run_gate
    def classify(self, rules):
        path = self.root / "classification.json"
        path.write_text(json.dumps({"constraints": rules}))
        return path

    def valuation(self, payload):
        path = self.root / "dcf.json"
        path.write_text(json.dumps(payload))
        return path

    def test_classification_only_defers_downstream_constraints(self):
        rules = ["require-failure-probability", "no-fcff-valuation", "no-earnings-multiple"]
        result = self.run_gate("--classification", self.classify(rules))
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        skipped = {item["check"] for item in report["skipped"]}
        self.assertTrue({"constraints:" + rule for rule in rules} <= skipped)
        summary = next(item for item in report["findings"] if item["check"] == "constraints")
        self.assertEqual(summary["detail"]["evaluated"], [])
        self.assertCountEqual(summary["detail"]["pending"], rules)

    def test_produced_dcf_must_carry_valid_required_probability(self):
        classification = self.classify(["require-failure-probability"])
        for probability in (None, 0, -0.1, 1.1, True, "0.2"):
            with self.subTest(probability=probability):
                result = self.run_gate("--classification", classification,
                                       "--dcf", self.valuation({"failure": {"probability": probability}}))
                self.assertEqual(result.returncode, 1, result.stderr)
        for probability in (0.2, 1):
            with self.subTest(probability=probability):
                result = self.run_gate("--classification", classification,
                                       "--dcf", self.valuation({"failure": {"probability": probability}}))
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_unknown_rules_are_manual_review_not_claimed_as_evaluated(self):
        result = self.run_gate("--classification", self.classify(["no-governance-discount"]))
        report = json.loads(result.stdout)
        summary = next(item for item in report["findings"] if item["check"] == "constraints")
        self.assertEqual(summary["detail"]["evaluated"], [])
        self.assertEqual(summary["detail"]["manual"], ["no-governance-discount"])
        self.assertIn("constraints:no-governance-discount", {item["check"] for item in report["skipped"]})

    def test_constraint_shape_failure_stays_structured(self):
        for rules in (None, "require-failure-probability", [{"rule": []}], [False], [""]):
            with self.subTest(rules=rules):
                result = self.run_gate("--classification", self.classify(rules))
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertFalse(json.loads(result.stdout)["passed"])
                self.assertNotIn("Traceback", result.stderr)

    def test_missing_method_is_pending_and_forbidden_method_fails(self):
        classification = self.classify(["no-fcff-valuation"])
        result = self.run_gate("--classification", classification, "--dcf", self.valuation({}))
        self.assertIn("constraints:no-fcff-valuation", {
            item["check"] for item in json.loads(result.stdout)["skipped"]})
        result = self.run_gate("--classification", classification,
                               "--dcf", self.valuation({"method": "fcff"}))
        self.assertEqual(result.returncode, 1)

    def test_relative_rule_defers_missing_names_and_checks_named_multiples(self):
        classification = self.classify(["no-earnings-multiple"])
        relative = self.root / "relative.json"
        for payload, expected_code, pending in (
                ({}, 0, True),
                ({"multiples": [{"multiple": "EV/Sales"}]}, 0, False),
                ({"multiples": [{"multiple": "P/E"}]}, 1, False)):
            with self.subTest(payload=payload):
                relative.write_text(json.dumps(payload))
                result = self.run_gate("--classification", classification, "--relative", relative)
                self.assertEqual(result.returncode, expected_code, result.stderr)
                skipped = {item["check"] for item in json.loads(result.stdout)["skipped"]}
                self.assertEqual("constraints:no-earnings-multiple" in skipped, pending)


class ValuationConsumedValueTests(unittest.TestCase):
    setUp = ValuationInputValidationTests.setUp
    run_gate = ValuationInputValidationTests.run_gate

    def check_payload(self, flag, payload, expected_code):
        path = self.root / (flag + '.json')
        path.write_text(json.dumps(payload))
        result = self.run_gate('--' + flag, path)
        self.assertEqual(result.returncode, expected_code, result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report['passed'], expected_code == 0)
        return report

    def test_explicit_zero_beta_is_checked_without_nested_fallback(self):
        report = self.check_payload('capital', {'levered_beta': 0, 'beta': {'levered': 1}}, 1)
        self.assertIn('beta_range', {f['check'] for f in report['findings']})
        report = self.check_payload('capital', {'beta': {'levered': 0}}, 1)
        self.assertNotIn('beta_range', {s['check'] for s in report['skipped']})

    def test_weights_cannot_hide_invalid_components_behind_a_sum_of_one(self):
        for weights in ({'equity': 1.2, 'debt': -.2}, {'equity': True},
                        {'equity': 1, 'debt': 'unknown'}, {'equity': 1, 'debt': None}, {}):
            with self.subTest(weights=weights):
                self.check_payload('capital', {'weights': weights}, 1)
        self.check_payload('capital', {'weights': {'equity': .8, 'debt': .2, 'preferred': 0}}, 0)

    def test_consumed_nested_shapes_and_numbers_fail_as_json(self):
        cases = [
            ('capital', {'currency': ['USD']}),
            ('capital', {'weights': []}),
            ('capital', {'levered_beta': '1.0'}),
            ('capital', {'beta': {'levered': False}}),
            ('capital', {'cost_of_equity': {'riskfree_rate': '3%'}}),
            ('capital', {'riskfree_rate': 10 ** 400}),
            ('dcf', {'terminal': []}),
            ('dcf', {'terminal': {'growth_rate': '.02'}}),
            ('dcf', {'forecast': {}}),
            ('dcf', {'forecast': [False]}),
            ('dcf', {'forecast': [{'tax_rate': True}]}),
            ('dcf', {'bridge': {'value_of_operating_assets': 100, 'equity_value': 100,
                                'less_debt': None}}),
            ('dcf', {'value_per_share': '10'}),
        ]
        for flag, payload in cases:
            with self.subTest(flag=flag, payload=payload):
                report = self.check_payload(flag, payload, 1)
                self.assertTrue(all(f['check'] == 'artifact_shape' for f in report['findings']))
                self.assertTrue(all(f['detail']['field'] for f in report['findings']))

    def test_positive_terminal_growth_requires_positive_return(self):
        for roc in (0, -.01):
            with self.subTest(roc=roc):
                report = self.check_payload('dcf', {'terminal': {
                    'growth_rate': .02, 'return_on_capital': roc, 'reinvestment_rate': .2}}, 1)
                self.assertIn('terminal_reinvestment', {f['check'] for f in report['findings']})

    def test_terminal_no_disinvestment_convention_is_checked(self):
        for growth in (0, -.005):
            for rate, expected in ((0, 0), (.5, 1), (-.1, 1)):
                with self.subTest(growth=growth, rate=rate):
                    self.check_payload('dcf', {'terminal': {
                        'growth_rate': growth, 'return_on_capital': .05,
                        'reinvestment_rate': rate}}, expected)

    def test_zero_share_count_is_an_error_not_a_silent_skip(self):
        self.check_payload('dcf', {'bridge': {'value_of_operating_assets': 100,
            'equity_value': 100, 'shares_outstanding': 0}, 'value_per_share': 10}, 1)

    def test_engine_terminal_outputs_match_validator_convention(self):
        engine = VALIDATOR.parents[2] / 'dcf-valuation-engine/resources/dcf.py'
        example = subprocess.run([sys.executable, str(engine), 'value', '--example'],
                                 capture_output=True, text=True, check=True)
        payload = json.loads(example.stdout)
        for growth in (.02, 0, -.005):
            with self.subTest(growth=growth):
                payload['terminal']['growth_rate'] = growth
                path = self.root / 'drivers.json'
                path.write_text(json.dumps(payload))
                generated = subprocess.run([sys.executable, str(engine), 'value', '--in', str(path)],
                                           capture_output=True, text=True, check=True)
                dcf = json.loads(generated.stdout)
                report = self.check_payload('dcf', dcf, 0)
                finding = next(f for f in report['findings'] if f['check'] == 'terminal_reinvestment')
                self.assertEqual(finding['severity'], 'INFO')


    def test_missing_tax_rows_are_skipped_without_hiding_observed_failures(self):
        for rows, expected in (([{'year': 1}], 0),
                               ([{'year': 1, 'tax_rate': None}], 0),
                               ([{'tax_rate': .2}, {}], 0),
                               ([{'tax_rate': 1.5}, {}], 1)):
            with self.subTest(rows=rows):
                report = self.check_payload('dcf', {'forecast': rows}, expected)
                self.assertIn('tax_rate', {x['check'] for x in report['skipped']})
                self.assertFalse(any(f['check'] == 'tax_rate' and f['severity'] == 'INFO'
                                     for f in report['findings']))
                if expected:
                    self.assertTrue(any(f['check'] == 'tax_rate' and f['severity'] == 'ERROR'
                                        for f in report['findings']))

    def test_per_share_check_does_not_depend_on_operating_bridge_completeness(self):
        self.check_payload('dcf', {'bridge': {'shares_outstanding': 0}, 'value_per_share': 10}, 1)
        report = self.check_payload('dcf', {'bridge': {'shares_outstanding': 10}, 'value_per_share': 10}, 0)
        self.assertIn('value_per_share', {x['check'] for x in report['skipped']})
        report = self.check_payload('dcf', {'bridge': {'shares_outstanding': 10,
            'equity_in_common_stock': 100}, 'value_per_share': 10}, 0)
        self.assertTrue(any(f['check'] == 'value_per_share' and f['severity'] == 'INFO'
                            for f in report['findings']))
