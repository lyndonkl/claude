"""Check public knowledge-tool arguments and coverage failure behavior."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / "knowledge/tools"


class KnowledgeToolTests(unittest.TestCase):
    def test_worklist_cannot_overwrite_source_or_link_alias(self):
        for kind in ("same", "symlink", "hardlink"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as scratch:
                root = Path(scratch)
                source = root / "corpus" / "input.pdf"
                source.parent.mkdir()
                source.write_bytes(b"source sentinel")
                target = source if kind == "same" else root / "worklist.json"
                if kind == "symlink":
                    target.symlink_to(source)
                elif kind == "hardlink":
                    os.link(source, target)
                result = subprocess.run([sys.executable, str(TOOLS / "gen_worklist.py"),
                                         "--source-root", str(source.parent), "--pdf-only",
                                         "--output", str(target)], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertRegex(result.stderr, "aliases a source|source workbook and output must be different")
                self.assertEqual(source.read_bytes(), b"source sentinel")

    def test_colliding_pdf_slugs_fail_before_reading_or_writing(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            for name in ("a b.pdf", "a_b.pdf"):
                (root / name).write_bytes(b"source sentinel")
            target = root / "worklist.json"
            result = subprocess.run([sys.executable, str(TOOLS / "gen_worklist.py"),
                                     "--source-root", str(root), "--pdf-only",
                                     "--output", str(target)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("slug collision", result.stderr)
            self.assertFalse(target.exists())

    def test_ambiguous_coverage_contracts_cannot_report_complete(self):
        first = {"slug": "same", "start": 1, "end": 1, "path": "/source/a.pdf"}
        cases = [
            {"pdf": [first, first], "xls": [], "total_unique_pages": 2},
            {"pdf": [first, dict(first, start=2, end=2, path="/source/b.pdf")], "xls": [], "total_unique_pages": 2},
            {"pdf": [first], "xls": [], "total_unique_pages": 2},
            {"pdf": [], "xls": [{"slug": "same"}, {"slug": "same"}], "total_unique_pages": 0},
        ]
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            page = root / "pages/same/p0001-p0001.md"
            page.parent.mkdir(parents=True)
            page.write_text("## p.1\nOne note cannot cover two sources.\n")
            for payload in cases:
                with self.subTest(payload=payload):
                    worklist = root / "input.json"
                    worklist.write_text(json.dumps(payload))
                    result = subprocess.run([sys.executable, str(TOOLS / "verify_coverage.py"),
                                             "--knowledge-root", str(root), "--worklist", str(worklist)],
                                            capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("invalid worklist", result.stderr)
                    self.assertNotIn("COMPLETE", result.stdout)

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

    def test_workbook_links_and_directory_export_children_cannot_alias_source(self):
        cases = [
            ("gen_tables.py", "--output", None),
            ("mk_tables_divginzu.py", "--output", None),
            ("../spreadsheets/gen_tables.py", "--output", None),
            ("export_tables.py", "--output-dir", "_ind.md"),
            ("export_tables.py", "--output-dir", "_cty.md"),
        ]
        for script, option, child in cases:
            for link_kind in ("hardlink", "symlink"):
                with self.subTest(script=script, child=child, link=link_kind), tempfile.TemporaryDirectory() as scratch:
                    root = Path(scratch)
                    source = root / "source.xls"
                    source.write_bytes(b"source sentinel")
                    target = root / "tables" if child else root / "tables.md"
                    if child:
                        target.mkdir()
                    linked_file = target / child if child else target
                    if link_kind == "hardlink":
                        os.link(source, linked_file)
                    else:
                        linked_file.symlink_to(source)
                    result = subprocess.run([sys.executable, str(TOOLS / script), "--input", str(source),
                                             option, str(target)], capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertRegex(result.stderr, "aliases a source|source workbook and output must be different")
                    self.assertEqual(source.read_bytes(), b"source sentinel")
                    if child == "_cty.md":
                        self.assertFalse((target / "_ind.md").exists(), "must validate all targets before writing any")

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
