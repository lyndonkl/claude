"""Exercise the installed CLI against a small repository from an unrelated directory."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

RESOURCES = Path(__file__).resolve().parents[1] / "skills/architecture-history/resources"


class HistoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="architecture study ")
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name)
        self.repo = self.work / "source tree"
        self.repo.mkdir()
        self.db = self.work / "memory.sqlite"
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        (self.repo / "app.py").write_text("jobs = {}\ndef submit(key):\n    return jobs.setdefault(key, object())\n")
        (self.repo / "test_app.py").write_text("from app import submit\na = submit(1)\nassert a == submit(1)\n")
        self.git("add", ".")
        self.git("commit", "-qm", "first upload")
        raw = (RESOURCES / "snapshot.md").read_text().split("```json")[1].split("```")[0]
        self.model = json.loads(raw)
        self.model["evidence"]["make"].update(start=2, end=3)
        self.model["commit"] = self.git("rev-parse", "HEAD")
        (self.repo / "app.py").write_text("# later\n# SECOND_VERSION\n# more\n")
        self.git("commit", "-qam", "next")
        self.second = dict(self.model, id="M1", previous="M0", commit=self.git("rev-parse", "HEAD"))

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def cli(self, *args, error=None):
        cmd = [sys.executable, "-B", str(RESOURCES / "history.py"), "--repo", self.repo, "--db", self.db, *args]
        out = subprocess.run(cmd, cwd=self.work, capture_output=True, text=True)
        if error:
            self.assertNotEqual(out.returncode, 0)
            self.assertIn(error, out.stderr)
        else:
            self.assertEqual(out.returncode, 0, out.stderr)
            return out.stdout if out.stdout.startswith("###") else json.loads(out.stdout)

    def save(self, model, error=None, mode="record"):
        draft = self.work / "draft.json"
        draft.write_text(json.dumps(model))
        return self.cli(mode, draft, error=error)

    def test_separate_assignment_rejects_wrong_id_or_valid_but_later_commit(self):
        draft = self.work / "worker.json"
        draft.write_text(json.dumps(self.model))
        for mode in ("check", "record"):
            self.cli(mode, draft, "--expect", "other", self.model["commit"], error="assigned milestone")
            self.cli(mode, draft, "--expect", "M0", self.second["commit"], error="assigned milestone")
        self.assertFalse(self.db.exists())
        args = (draft, "--expect", "M0", self.model["commit"])
        self.assertEqual(self.cli("check", *args)["status"], "checked")
        self.assertEqual(self.cli("record", *args)["status"], "recorded")
        self.assertEqual(self.cli("recall", "M0"), self.model)
        self.cli("recall", "missing", error="unknown milestone")

    def test_resume_cutoff_and_late_correction(self):
        page = self.cli("timeline", "--limit", "1")
        self.assertEqual(page["commits"], [self.model["commit"]])
        self.assertTrue(page["more"])
        self.assertEqual(self.save(self.model, mode="check")["status"], "checked")
        self.assertFalse(self.db.exists())
        self.assertEqual(self.save(self.model)["status"], "recorded")
        self.assertEqual(self.save(self.model)["status"], "already recorded")
        self.save(dict(self.model, next="overwrite"), "already used")
        self.save(self.second)
        self.assertEqual(self.cli("status")["head"], "M1")
        self.save(dict(self.second, id="M2"), "stale previous")
        self.save(dict(self.model, id="M2", previous="M1"), "backwards")
        note = ("note", "review1", "--about", "M0", "--kind", "interpretation", "--body", "later reason")
        self.cli(*note, "--at", "M0", error="current milestone")
        self.cli(*note, "--at", "M1")
        self.assertEqual(self.cli(*note, "--at", "M1")["status"], "already recorded")
        self.assertEqual(self.cli("notes", "--at", "M0"), [])
        self.assertEqual(self.cli("notes", "--at", "M1")[0]["about"], "M0")
        packet = self.cli("recall", "M0", "--excerpts")
        self.assertNotIn("SECOND_VERSION", str(packet))
        self.assertNotIn("later reason", str(packet))
        self.assertIn("setdefault", packet["excerpts"]["make"])
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_bad_draft_cannot_advance_or_mix_checkouts(self):
        self.save(self.model)
        for mutation, error in [
            (lambda m: m["rules"]["import.identity"].update(contract="New contract"), "version"),
            (lambda m: m["rules"]["import.identity"].update(refs=["make"]), "test evidence"),
            (lambda m: m["rules"]["import.identity"].update(
                rationale={"text": "Intent", "refs": ["make"]}), "documentary"),
            (lambda m: m["elements"]["app"].update(parent="user"), "wrong parent"),
            (lambda m: m["links"]["submit"].update(target="gone"), "broken link"),
            (lambda m: m["scenarios"]["upload"].update(steps=["submit"]*2), "disconnected"),
            (lambda m: m["evidence"]["make"].update(end=50), "line range"),
            (lambda m: m["evidence"]["make"].update(path="../outside"), "relative Git path"),
        ]:
            with self.subTest(error=error):
                candidate = copy.deepcopy(self.second)
                mutation(candidate)
                self.save(candidate, error)
        self.assertEqual(self.cli("status")["head"], "M0")
        self.repo = self.work / "other checkout"
        self.repo.mkdir()
        self.git("init", "-q")
        self.cli("status", error="another checkout")

    def test_missing_or_unsafe_database(self):
        self.cli("status", error="no memory")
        self.assertFalse(self.db.exists())
        self.db = self.repo / "data.db"
        self.save(self.model, "outside")
        self.assertFalse(self.db.exists())

    def test_branch_and_idempotent_correction(self):
        self.save(self.model)
        self.save(dict(self.model, id="M0a", previous="M0", next="recheck"))
        self.git("switch", "-qc", "another", self.model["commit"])
        self.git("commit", "--allow-empty", "-qm", "alternate")
        self.save(dict(self.second, previous="M0a"), "outside first-parent")
        self.assertEqual(self.cli("status")["head"], "M0a")

    def test_views_collapse_scopes_and_isolate_rule_evidence(self):
        self.model["elements"]["handler"] = dict(
            kind="component", parent="app", name='Entry"]\nclick x <a>', description="Submit", refs=["make"])
        self.model["links"]["submit"]["target"] = "handler"
        self.model["elements"]["queue"] = dict(
            kind="container", parent="imports", name="Queue", description="Queues", refs=["make"])
        self.model["links"]["send"] = dict(
            source="handler", target="queue", label="Send file", refs=["make"])
        self.model["scenarios"]["upload"]["steps"].append("send")
        self.model["evidence"]["other"] = dict(
            path="test_app.py", kind="test", start=1, end=1, symbol="UNRELATED")
        self.model["rules"]["another"] = dict(
            self.model["rules"]["import.identity"], refs=["other"], contract="UNRELATED")
        self.save(self.model)
        overview = self.cli("view", "M0", "context", "imports")
        self.assertIn("Uploader", overview)
        self.assertIn("Imports", overview)
        self.assertNotIn("Entry", overview)
        self.assertNotIn("Queue", overview)
        containers = self.cli("view", "M0", "containers", "imports")
        self.assertIn("Import app", containers)
        self.assertIn("Queue", containers)
        components = self.cli("view", "M0", "components", "app")
        self.assertIn("Entry", components)
        self.assertNotIn("\nclick", components)
        self.assertNotIn("<a>", components)
        self.assertIn("Queue", components)
        self.assertIn("2. Send file", self.cli("view", "M0", "scenario", "upload"))
        self.assertIn("decides", self.cli("view", "M0", "matrix"))
        packet = self.cli("packet", "M0", "import.identity")
        self.assertEqual(set(packet["elements"]), set(self.model["elements"]))
        self.assertEqual(set(packet["excerpts"]), {"make", "repeat"})
        self.assertNotIn("UNRELATED", str(packet))
        self.cli("view", "M0", "changes", error="no predecessor")
        self.cli("view", "M0", "components", "user", error="requires a container")
        self.cli("packet", "M0", "unknown", error="unknown scope or rule")

    def test_review_packet_keeps_primary_evidence_and_omits_the_verdict(self):
        rule = self.model["rules"]["import.identity"]
        rule.update(refs=["repeat"], detail="AUTHOR_GUESS", question="AUTHOR_HINT")
        self.model["evidence"]["unused"] = dict(path="app.py", kind="source", start=1, end=1)
        self.save(self.model)
        self.save(self.second)
        review = self.cli("packet", "M0", "import.identity", "--review")
        self.assertEqual(set(review), {"id", "commit", "rule", "claim", "obligation",
                                       "evidence", "excerpts"})
        self.assertEqual(review["id"], "M0")
        self.assertEqual(review["commit"], self.model["commit"])
        self.assertEqual(review["rule"], "import.identity")
        self.assertEqual(review["claim"], rule["contract"])
        self.assertEqual(set(review["evidence"]), {"make", "repeat"})
        self.assertEqual(set(review["excerpts"]), {"make", "repeat"})
        self.assertIn("setdefault", review["excerpts"]["make"])
        for marker in ["AUTHOR_", "supported", "SECOND_VERSION", "decides"]:
            self.assertNotIn(marker, str(review))
        self.assertIn("AUTHOR_GUESS", str(self.cli("packet", "M0", "import.identity")))

    def test_semantic_comparison(self):
        self.save(self.model)
        self.second["rules"]["import.identity"].update(
            version=2, contract="Allow the same file again with a new request ID.")
        self.save(self.second)
        delta = self.cli("view", "M1", "changes")
        self.assertEqual(delta["links"], {})
        self.assertEqual(delta["elements"], {})
        self.assertEqual(delta["roles"], {})
        self.assertIn("import.identity", delta["rules"])
        third = copy.deepcopy(self.second)
        third.update(id="M2", previous="M1")
        third["rules"]["import.identity"]["roles"][0]["role"] = "supplies"
        third["evidence"]["make"]["symbol"] = "other"
        self.save(third)
        delta = self.cli("view", "M2", "changes")
        self.assertEqual(delta["rules"], {})
        self.assertEqual(delta["roles"]["import.identity"]["after"]["app"], "supplies")
        self.assertIn("make", delta["evidence"])
