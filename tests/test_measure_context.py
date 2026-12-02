import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.measure_context import measure


class ContextMeasurementTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("skills/shared/SKILL.md", "description: Method", "é\n")
        self.write("agents/one.md", "description: First\nskills: shared, shared", "One\n")
        self.write("agents/two.md", "description: Second\nskills: [shared]", "Two\n")

    def write(self, name, metadata, body):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\n{metadata}\n---\n{body}", encoding="utf-8")

    def test_shared_preload_counted_once_per_agent_and_once_in_library(self):
        report = measure(self.root)
        self.assertEqual(report["totals"]["declared_preload_edges"], 2)
        self.assertEqual(report["totals"]["distinct_skill_body_chars"], 2)
        self.assertEqual(report["agents"]["one"]["preload_body_chars"], 2)
        self.assertEqual(report["agents"]["two"]["agent_plus_declared_preloads_chars"], 6)

    def test_unicode_bytes_are_not_character_or_token_counts(self):
        skill = measure(self.root)["skills"]["shared"]
        self.assertEqual(skill["body_chars"], 2)
        self.assertEqual(skill["body_utf8_bytes"], 3)

    def test_missing_preload_is_failure_not_zero_cost(self):
        self.write("agents/one.md", "description: First\nskills: missing", "One\n")
        with self.assertRaisesRegex(ValueError, "missing preload"):
            measure(self.root)

    def test_crlf_source_bytes_are_preserved(self):
        path = self.root / "skills/shared/SKILL.md"
        path.write_bytes("---\r\ndescription: Method\r\n---\r\né\r\n".encode("utf-8"))
        skill = measure(self.root)["skills"]["shared"]
        self.assertEqual(skill["body_chars"], 3)
        self.assertEqual(skill["body_utf8_bytes"], 4)

    def test_cli_explicit_repo_from_unrelated_directory(self):
        script = Path(__file__).resolve().parents[1] / "scripts/measure_context.py"
        result = subprocess.run([sys.executable, str(script), "--repo", str(self.root)],
                                cwd=self.temp.name, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["totals"]["agents"], 2)


if __name__ == "__main__":
    unittest.main()
