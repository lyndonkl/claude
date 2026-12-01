"""Check public knowledge-tool arguments and coverage failure behavior."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / "knowledge/tools"


class KnowledgeToolTests(unittest.TestCase):
    def test_help_does_not_need_source_corpus_or_optional_libraries(self):
        for name in ("gen_worklist.py", "verify_coverage.py", "gen_tables.py", "export_tables.py",
                     "mk_tables_divginzu.py", "../spreadsheets/gen_tables.py"):
            result = subprocess.run([sys.executable, str(TOOLS / name), "--help"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_source_root_fails_before_optional_imports(self):
        with tempfile.TemporaryDirectory() as scratch:
            result = subprocess.run([sys.executable, str(TOOLS / "gen_worklist.py"),
                                     "--source-root", str(Path(scratch) / "missing")], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("existing directory", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_workbook_source_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as scratch:
            workbook = Path(scratch) / "source.xls"
            workbook.write_text("sentinel")
            command = [sys.executable, str(TOOLS / "mk_tables_divginzu.py"),
                       "--input", str(workbook), "--output", str(workbook)]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("different paths", result.stderr)
            self.assertEqual(workbook.read_text(), "sentinel")

    def test_coverage_uses_supplied_worklist_and_detects_a_missing_page(self):
        with tempfile.TemporaryDirectory(prefix="knowledge coverage ") as scratch:
            root = Path(scratch)
            page = root / "pages/synthetic/p0001-p0002.md"
            page.parent.mkdir(parents=True)
            page.write_text("## p.1\nfirst\n## p.2\nsecond\n")
            worklist = root / "input.json"
            worklist.write_text(json.dumps({"pdf": [{"slug": "synthetic", "start": 1, "end": 2}],
                                           "xls": [], "total_unique_pages": 2}))
            command = [sys.executable, str(TOOLS / "verify_coverage.py"),
                       "--knowledge-root", str(root), "--worklist", str(worklist)]
            complete = subprocess.run(command, cwd=scratch, capture_output=True, text=True)
            self.assertEqual(complete.returncode, 0, complete.stderr)
            page.write_text("## p.1\nfirst only\n")
            missing = subprocess.run(command, cwd=scratch, capture_output=True, text=True)
            self.assertEqual(missing.returncode, 1)
            self.assertIn("synthetic p.2", missing.stdout)
