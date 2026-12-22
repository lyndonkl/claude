"""Exercise the shipped story maps and reject broken references without touching a draft."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


RESOURCES = Path(__file__).resolve().parents[1] / "skills/writing-checklist/resources"
EXAMPLES = RESOURCES / "examples/struct"


class StoryMapTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "struct/flood"
        shutil.copytree(EXAMPLES / "flood", self.root)
        self.story = self.root / "story.json"
        self.scene = self.root / "scenes/s02/scene.json"

    def run_check(self, path=None, valid=True):
        result = subprocess.run([sys.executable, str(RESOURCES / "validate_story_map.py"),
                                 str(path or self.root)], capture_output=True, text=True, timeout=10)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, 0 if valid else 1, result.stderr)
        return result.stdout

    def test_both_examples_and_a_piece_without_scenes(self):
        for example in ("rollback", "flood"):
            self.run_check(EXAMPLES / example)
        book = json.loads(self.story.read_text())
        book["structure"].update(points=[], telling=[], scenes={}, climax_point=None)
        book["checks"] = []
        self.story.write_text(json.dumps(book))
        shutil.rmtree(self.root / "scenes")
        self.run_check()

    def test_reorder_revisit_and_stale_version_leave_originals_alone(self):
        book = json.loads(self.story.read_text())
        book["draft_version"] = "new-draft"
        telling = book["structure"]["telling"]
        telling.insert(0, dict(telling[2], id="flash", point_ids=["p03"], withhold="The retreat"))
        book["structure"]["planned_order"] = [item["id"] for item in reversed(telling)]
        self.story.write_text(json.dumps(book))
        before = {p: p.read_bytes() for p in self.root.rglob("*.json")}
        self.assertIn("s02", self.run_check())
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*.json")})

    def test_bad_revisions_ids_sources_and_links(self):
        for path, keys, value in [
            (self.story, ["revision"], True),
            (self.story, ["schema_version"], 2),
            (self.story, ["structure", "points", 1, "id"], "p01"),
            (self.story, ["structure", "points", 0, "phase"], "invented"),
            (self.story, ["structure", "climax_point"], "p01"),
            (self.story, ["structure", "telling", 0, "point_ids"], ["missing"]),
            (self.story, ["structure", "telling", 0, "scene_id"], "../other"),
            (self.story, ["structure", "planned_order"], ["b01", "b01"]),
            (self.scene, ["scene_id"], "s03"),
            (self.scene, ["piece_id"], "rollback"),
            (self.scene, ["details", 0, "source"], "missing ¶3"),
            (self.scene, ["atmosphere", "support"], ["missing"]),
            (self.scene, ["status"], "parked"),
        ]:
            with self.subTest(keys=keys):
                original = path.read_text()
                data = target = json.loads(original)
                for key in keys[:-1]:
                    target = target[key]
                target[keys[-1]] = value
                path.write_text(json.dumps(data))
                self.run_check(valid=False)
                path.write_text(original)

    def test_replacements_can_chain_but_cannot_cycle(self):
        book = json.loads(self.story.read_text())
        for sid, replacement in [("old", "split"), ("split", "s02")]:
            book["structure"]["scenes"][sid] = "Earlier version"
            path = self.root / "scenes" / sid / "scene.json"
            path.parent.mkdir()
            record = json.loads(self.scene.read_text())
            record.update(scene_id=sid, status="superseded", superseded_by=[replacement])
            path.write_text(json.dumps(record))
        self.story.write_text(json.dumps(book))
        self.run_check()
        record["superseded_by"] = ["old"]
        path.write_text(json.dumps(record))
        self.run_check(valid=False)

    def test_damaged_or_interrupted_saves(self):
        original = self.scene.read_text()
        for body in ("{", '{"extra":1,"extra":2,' + original[1:], '{"extra":NaN,' + original[1:]):
            self.scene.write_text(body)
            self.run_check(valid=False)
        self.scene.write_text(original)
        shutil.copytree(self.scene.parent, self.root / "scenes/unlinked")
        self.run_check(valid=False)

    def test_missing_and_linked_scene_folders(self):
        moved = self.root.parent / "other"
        self.scene.parent.rename(moved)
        self.run_check(valid=False)
        self.scene.parent.symlink_to(moved, target_is_directory=True)
        self.run_check(valid=False)
