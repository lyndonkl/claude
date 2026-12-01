"""Offline response-contract tests; do not execute fetchers or model normalization."""

from copy import deepcopy
import itertools
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker, ValidationError


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "skills/fetch-preprint-recent/resources/literature-search-result.schema.json"
FIXTURE = ROOT / "tests/fixtures/literature-handoff.json"
SOURCES = ("biorxiv", "medrxiv", "pubmed", "arxiv")


class LiteratureHandoffTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads(SCHEMA.read_text())
        Draft202012Validator.check_schema(schema)
        cls.validator = Draft202012Validator(schema, format_checker=FormatChecker())
        cls.fixture = json.loads(FIXTURE.read_text())

    def response(self):
        return deepcopy(self.fixture["expected_response"])

    def empty_complete(self):
        result = self.response()
        result.update(status="complete", records=[], warnings=[], errors=[],
                      sources=dict.fromkeys(SOURCES, "complete"))
        return result

    def test_partial_fixture_retains_nullable_abstract_and_source_diagnostics(self):
        result = self.response()
        self.validator.validate(result)
        self.assertIsNone(result["records"][0]["abstract"])
        self.assertEqual(result["records"][0]["source"], "biorxiv")
        self.assertEqual(result["records"][0]["also_versions"][0]["source"], "arxiv")
        self.assertEqual(result["errors"][0]["source"], "pubmed")

    def test_complete_empty_is_distinct_from_failed_or_capped_empty(self):
        result = self.empty_complete()
        self.validator.validate(result)
        result["sources"]["arxiv"] = "partial"
        result["warnings"] = [{"source": "arxiv", "code": "capped", "message": "Page cap reached."}]
        with self.assertRaises(ValidationError):
            self.validator.validate(result)  # Cannot call capped retrieval complete.
        result["status"] = "partial"
        self.validator.validate(result)
        result["warnings"] = []
        with self.assertRaises(ValidationError):
            self.validator.validate(result)  # Partial coverage needs a diagnostic.

    def test_failure_threshold_preserves_the_three_source_stop_rule(self):
        for count in range(1, 5):
            for failed in itertools.combinations(SOURCES, count):
                with self.subTest(failed=failed):
                    result = self.empty_complete()
                    result["sources"].update(dict.fromkeys(failed, "failed"))
                    result["errors"] = [{"source": s, "code": "fetch_error", "message": "Unavailable."} for s in failed]
                    result["status"] = "partial" if count < 3 else "failed"
                    self.validator.validate(result)
                    result["status"] = "failed" if count < 3 else "partial"
                    with self.assertRaises(ValidationError):
                        self.validator.validate(result)

    def test_invalid_input_means_no_sources_attempted_and_no_records(self):
        result = self.empty_complete()
        result.update(status="invalid_input", sources=dict.fromkeys(SOURCES, "not_attempted"),
                      errors=[{"source": None, "code": "invalid_input", "message": "query is required"}])
        self.validator.validate(result)
        result["records"] = self.response()["records"]
        with self.assertRaises(ValidationError):
            self.validator.validate(result)
        result["records"] = []
        result["sources"]["pubmed"] = "complete"
        with self.assertRaises(ValidationError):
            self.validator.validate(result)

    def test_legacy_server_and_empty_abstract_must_be_normalized(self):
        for field, value in (("server", "biorxiv"), ("abstract", ""), ("abstract", "  "),
                             ("date", "2030-02-30"), ("url", "not-a-url")):
            with self.subTest(field=field, value=value):
                result = self.response()
                result["records"][0][field] = value
                with self.assertRaises(ValidationError):
                    self.validator.validate(result)
        result = self.response()
        result["records"][0]["also_versions"] = [{"server": "arxiv", "url": "https://example.org/a"}]
        with self.assertRaises(ValidationError):
            self.validator.validate(result)

    def test_source_coverage_and_required_record_fields_cannot_disappear(self):
        result = self.response()
        del result["sources"]["pubmed"]
        with self.assertRaises(ValidationError):
            self.validator.validate(result)
        for field in ("id", "title", "authors", "abstract", "date", "source", "url"):
            result = self.response()
            del result["records"][0][field]
            with self.subTest(field=field), self.assertRaises(ValidationError):
                self.validator.validate(result)

    def test_whole_response_is_one_json_document_not_array_plus_warnings(self):
        with self.assertRaises(ValidationError):
            self.validator.validate(self.response()["records"])
        with self.assertRaises(json.JSONDecodeError):
            json.loads(json.dumps(self.response()) + '\n<warnings>partial</warnings>')
        result = self.response()
        result["warnings"] = ["missing abstract"]
        with self.assertRaises(ValidationError):
            self.validator.validate(result)


if __name__ == "__main__":
    unittest.main()
