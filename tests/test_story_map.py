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
        self.root = Path(temp.name) / "struct/fair"
        shutil.copytree(EXAMPLES / "fair", self.root)
        self.story = self.root / "story.json"
        self.scene = self.root / "scenes/s02/scene.json"

    def run_check(self, path=None, valid=True, outline=False):
        result = subprocess.run([sys.executable, str(RESOURCES / "validate_story_map.py"),
                                 str(path or self.root), *(["--outline"] if outline else [])],
                                capture_output=True, text=True, timeout=10)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, 0 if valid else 1, result.stderr)
        return result.stdout

    def test_all_examples_and_a_piece_without_scenes(self):
        for example in ("rollback", "fair", "concert", "library", "transfer", "repair"):
            self.run_check(EXAMPLES / example)
        book = json.loads(self.story.read_text())
        book["structure"].update(points=[], telling=[], scenes={}, climax_point=None)
        book["structure"].pop("scope")
        book["story"] = {}
        book["decisions"] = []
        book["checks"] = []
        self.story.write_text(json.dumps(book))
        shutil.rmtree(self.root / "scenes")
        self.run_check()

    def test_chapter_model_references_real_checks_and_methods(self):
        model = json.loads((RESOURCES / "story-model.json").read_text())
        rows = model["chapters"]
        self.assertEqual([row["chapter"] for row in rows], list(range(1, 14)))
        self.assertEqual(set(model["levels"]), set().union(*(r["levels"] for r in rows)))
        guide = (RESOURCES / "story-model.md").read_text()
        for row in rows:
            marks = " | ".join("●" if level in row["levels"] else "" for level in model["levels"])
            self.assertIn(f"| {row['chapter']}. {row['name']} | {marks} |", guide)
            for check in row["checks"]:
                for filename in ("checklist.md", "methods.md"):
                    self.assertIn(f"| `{check}` |", (RESOURCES / filename).read_text())
            for name in row["skills"]:
                self.assertTrue((RESOURCES.parents[1] / name / "SKILL.md").is_file(), name)

    def test_one_scene_spans_two_phases_but_only_one_action_is_linked(self):
        view = json.loads(self.run_check(outline=True))
        for phase in ("crisis", "resolution"):
            self.assertEqual(view["visits_by_phase"][phase], ["b04"])
        self.assertEqual(view["passages"]["b04"]["scene_id"], "s03")
        self.assertEqual(view["scenes"]["s03"]["actions"],
                         {"d02": {"character_ids": ["jo"], "point_ids": ["p06"]}})
        self.assertEqual(view["points"]["p06"], "resolution")
        self.assertNotIn("scene_id", view["passages"]["b05"])

    def test_return_to_one_scene_without_a_global_turn(self):
        root = EXAMPLES / "repair"
        raw = self.run_check(root, outline=True)
        view = json.loads(raw)
        self.assertEqual(view["points"], {})
        self.assertEqual(view["bookends"], {"opening": "b01", "return_at": "b03"})
        self.assertEqual(view["visits_by_phase"]["unassigned"], ["b01", "b02", "b03"])
        first, last = [view["passages"][key] for key in ("b01", "b03")]
        self.assertEqual(first["scene_id"], last["scene_id"])
        self.assertNotEqual(first["detail_ids"], last["detail_ids"])
        self.assertEqual(view["scenes"]["s01"]["turn_detail_id"], "d03")
        for field in ("source", "basis", "observation", "job", "change"):
            self.assertNotIn(f'"{field}"', raw)

    def test_inherit_only_mode_and_medium_and_honor_scene_choices(self):
        root = shutil.copytree(EXAMPLES / "repair", self.root.parent / "repair")
        story = root / "story.json"
        book = json.loads(story.read_text())
        arc = book["structure"]
        arc["telling"][0]["phase"] = "exposition"
        arc["narrative"].update(mode="story", form="personal_essay", medium="podcast")
        story.write_text(json.dumps(book))
        view = json.loads(self.run_check(root, outline=True))
        self.assertEqual(view["visits_by_phase"]["exposition"], ["b01"])
        self.assertEqual(view["scenes"]["s01"]["narrative"],
                         {"form": "vignette", "mode": "story", "medium": "podcast"})
        scene = root / "scenes/s01/scene.json"
        local = json.loads(scene.read_text())
        local["narrative"].update(mode="explanatory", medium=None)
        scene.write_text(json.dumps(local))
        arc["narrative"].update(form="first_person_issue_essay", medium="documentary_film")
        story.write_text(json.dumps(book))
        view = json.loads(self.run_check(root, outline=True))
        self.assertEqual(view["scenes"]["s01"]["narrative"],
                         {"form": "vignette", "mode": "explanatory", "medium": None})
        self.assertEqual(json.loads(story.read_text()), book)
        self.assertEqual(json.loads(scene.read_text()), local)

    def test_reject_broken_frames_and_narrative_choices(self):
        root = shutil.copytree(EXAMPLES / "repair", self.root.parent / "repair")
        path = root / "story.json"
        original = path.read_text()
        for field, change in [
            ("bookends", {"return_at": "missing"}), ("bookends", {"return_at": "b02"}),
            ("bookends", {"opening": "b03", "return_at": "b01"}),
            ("bookends", {"opening": "b01", "return_at": "b01"}),
            ("narrative", {"form": "podcast"}), ("narrative", {"medium": None}),
            ("narrative", {"question_ids": ["gone"]}), ("narrative", {"basis": ""}),
        ]:
            with self.subTest(change=change):
                book = json.loads(original)
                book["structure"][field].update(change)
                path.write_text(json.dumps(book))
                self.assertEqual(self.run_check(root, valid=False, outline=True), "")

    def test_reject_unlinked_actions_and_conflicting_phases(self):
        scene = self.root / "scenes/s03/scene.json"
        original = scene.read_text()
        for field, refs in [("character_ids", []), ("character_ids", ["lee"]),
                            ("character_ids", ["jo", "jo"]), ("point_ids", ["missing"]),
                            ("point_ids", ["p06", "p06"])]:
            with self.subTest(field=field, refs=refs):
                local = json.loads(original)
                local["details"][1]["action"][field] = refs
                scene.write_text(json.dumps(local))
                self.run_check(valid=False)
        for field, value in [("plot", {"focus": "Test", "turn_detail_id": "gone"}),
                             ("narrative", {"basis": "Test", "medium": "column"})]:
            local = json.loads(original)
            local[field] = value
            scene.write_text(json.dumps(local))
            self.run_check(valid=False)
        scene.write_text(original)
        book = json.loads(self.story.read_text())
        arc = book["structure"]
        arc["telling"][3]["phase"] = "resolution"
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)
        del arc["telling"][3]["phase"]
        arc["points"][5]["after"] = arc["points"][5]["before"]
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)

    def test_theme_can_precede_form_protagonist_and_points(self):
        book = json.loads(self.story.read_text())
        book["structure"].update(points=[], telling=[], scenes={}, climax_point=None)
        book["structure"].pop("scope")
        book.update(story={}, characters={}, defaults={}, checks=[], decisions=[])
        shutil.rmtree(self.root / "scenes")
        for theme in (None, {"statement": "Design shapes access.", "basis": "Three titles are hidden."}):
            with self.subTest(theme=theme):
                book["story"]["theme"] = theme
                self.story.write_text(json.dumps(book))
                self.run_check()

    def test_scene_interpretation_needs_a_theme_and_local_support(self):
        book = json.loads(self.story.read_text())
        del book["story"]["theme"]
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)
        scene = json.loads(self.scene.read_text())
        del scene["theme_link"]
        self.scene.write_text(json.dumps(scene))
        self.run_check()

    def test_reporting_question_can_precede_a_scene_and_later_be_disputed(self):
        book = json.loads(self.story.read_text())
        book.update(story={}, characters={}, defaults={}, checks=[], decisions=[])
        book["structure"].update(points=[], telling=[], scenes={}, climax_point=None)
        book["structure"].pop("scope")
        shutil.rmtree(self.root / "scenes")
        question = book["reporting"]["q02"]
        question.update(state="open", next="Check the advertised opening time.")
        del question["finding"], question["evidence"]
        self.story.write_text(json.dumps(book))
        self.run_check()
        book["sources"]["sign"] = {"title": "Door sign", "locator": "Photo of posted hours"}
        question.update(state="disputed", evidence=["program", "sign"],
                        finding="The two posted opening times differ.", next="Check the dates.")
        self.story.write_text(json.dumps(book))
        self.run_check()
        for evidence in (["program"], ["sign", "sign"], ["sign", "missing"]):
            with self.subTest(evidence=evidence):
                question["evidence"] = evidence
                self.story.write_text(json.dumps(book))
                self.run_check(valid=False)

    def test_reporting_is_optional_but_referenced_questions_must_exist(self):
        book = json.loads(self.story.read_text())
        del book["reporting"]
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)
        self.run_check(EXAMPLES / "rollback")
        # A question may be linked to a candidate even before it has details.
        root = self.root.parent / "rollback"
        shutil.copytree(EXAMPLES / "rollback", root)
        scene = root / "scenes/s01/scene.json"
        candidate = json.loads(scene.read_text())
        candidate["question_ids"] = ["q01"]
        scene.write_text(json.dumps(candidate))
        self.run_check(root, valid=False)
        path = root / "story.json"
        data = json.loads(path.read_text())
        data["reporting"] = {"q01": {
            "source": "note sentence 1", "kind": "recollection", "note": "A release changed.",
            "question": "What prompted the rollback?", "state": "open",
            "next": "Compare the recollection with the release log.",
        }}
        path.write_text(json.dumps(data))
        self.run_check(root)

    def test_accounts_preserve_the_basis_for_each_turn(self):
        root = self.root.parent / "library"
        shutil.copytree(EXAMPLES / "library", root)
        path = root / "scenes/s01/scene.json"
        original = path.read_text()
        for index, changes in [
            (1, {"basis": "recollection"}),
            (0, {"basis": "self_report"}),
            (1, {"basis": "disputed"}),
            (1, {"person": "visitor"}),
            (1, {"occasion": ""}),
            (1, {"kind": "invented"}),
            (3, {"basis": "verbatim", "treatment": "quote"}),
            (3, {"treatment": "quote"}),
            (3, {"basis": "inference"}),
            (3, {"treatment": "dialogue"}),
        ]:
            with self.subTest(index=index, changes=changes):
                scene = json.loads(original)
                scene["details"][index]["account"].update(changes)
                path.write_text(json.dumps(scene))
                self.run_check(root, valid=False)
        scene = json.loads(original)
        scene["details"][1]["account"].update(basis="disputed", treatment="hold")
        scene["details"][3]["account"].update(basis="self_report")
        path.write_text(json.dumps(scene))
        self.run_check(root)
        del scene["details"][1]["access"]
        path.write_text(json.dumps(scene))
        self.run_check(root, valid=False)

    def test_explanatory_question_can_precede_the_action(self):
        book = json.loads(self.story.read_text())
        book.update(story={}, characters={}, checks=[], decisions=[])
        arc = book["structure"]
        del arc["scope"]
        arc.update(points=[], telling=[], scenes={}, climax_point=None,
                   explanation={"question": "How are titles made visible?", "thread": "One display.",
                                "basis": "The display changes twice."})
        shutil.rmtree(self.root / "scenes")
        self.story.write_text(json.dumps(book))
        self.run_check()

    def test_a_return_can_reuse_one_scene_without_a_handoff(self):
        root = self.root.parent / "transfer"
        shutil.copytree(EXAMPLES / "transfer", root)
        path = root / "story.json"
        book = json.loads(path.read_text())
        blocks = book["structure"]["telling"]
        blocks[4].update(detail_ids=["d01"], point_ids=[], job="Show the receiving scan.")
        blocks[3], blocks[4] = blocks[4], blocks[3]
        blocks[4]["pause"].update(after="b05", resume_at="b06")
        blocks.append({"id": "b06", "form": "scene", "job": "Return to the display.",
                       "scene_id": "s03", "detail_ids": ["d02", "d03"], "point_ids": ["p03"]})
        path.write_text(json.dumps(book))
        self.run_check(root)

    def test_disputed_transfer_preserves_the_two_kinds_of_evidence(self):
        root = self.root.parent / "transfer"
        shutil.copytree(EXAMPLES / "transfer", root)
        path = root / "story.json"
        book = json.loads(path.read_text())
        arc = book["structure"]
        blocks = arc["telling"]
        self.assertEqual([b["form"] for b in blocks],
                         ["scene", "explanation", "scene", "explanation", "scene"])
        self.assertEqual(blocks[3]["question_ids"], ["q02"])
        link = blocks[4]["handoff"]
        self.assertEqual(link["question_ids"], ["q01"])
        del link["source"]
        link["reporting_gap"] = "The arriving code may be C71."
        book["reporting"]["q01"].update(state="disputed", finding="The log and the note differ.",
                                        next="Check the receiving slip.")
        book["checks"][0]["state"] = "revisit"
        # A proposed change of order must leave the observed passage links intact.
        arc["planned_order"] = [b["id"] for b in reversed(blocks)]
        path.write_text(json.dumps(book))
        before = {p: p.read_bytes() for p in root.rglob("*.json")}
        self.run_check(root)
        self.assertEqual(before, {p: p.read_bytes() for p in root.rglob("*.json")})

    def test_explanations_and_transfers_reject_broken_links(self):
        root = self.root.parent / "transfer"
        shutil.copytree(EXAMPLES / "transfer", root)
        path = root / "story.json"
        original = path.read_text()
        for keys, value in [
            (["explanation", "thread"], " "),
            (["explanation", "basis"], []),
            (["explanation", "question"], None),
            (["explanation", "question_ids"], ["missing"]),
            (["telling", 1, "pause", "claim"], ""),
            (["telling", 1, "source"], None),
            (["telling", 2, "handoff", "from"], "b05"),
            (["telling", 2, "handoff", "from"], "b02"),
            (["telling", 2, "handoff", "from"], "b03"),
            (["telling", 2, "handoff", "from"], "missing"),
            (["telling", 2, "handoff", "cue"], " "),
            (["telling", 2, "handoff", "source"], "missing record"),
            (["telling", 2, "handoff", "source"], None),
            (["telling", 2, "handoff", "reporting_gap"], "An alternate source."),
            (["telling", 2, "handoff", "question_ids"], ["missing"]),
            (["telling", 3, "handoff"], {"from": "b01", "cue": "A slip.", "source": "log"}),
        ]:
            with self.subTest(keys=keys, value=value):
                book = json.loads(original)
                target = book["structure"]
                for key in keys[:-1]:
                    target = target[key]
                if value is None:
                    del target[keys[-1]]
                else:
                    target[keys[-1]] = value
                path.write_text(json.dumps(book))
                self.run_check(root, valid=False)

    def test_pause_follows_observed_order_even_with_a_different_plan(self):
        root = self.root.parent / "concert"
        shutil.copytree(EXAMPLES / "concert", root)
        path = root / "story.json"
        book = json.loads(path.read_text())
        arc = book["structure"]
        arc["planned_order"] = ["b02", "b01", "b03"]
        path.write_text(json.dumps(book))
        self.run_check(root)
        arc["telling"].reverse()
        path.write_text(json.dumps(book))
        self.run_check(root, valid=False)

    def test_pause_can_link_summaries_without_a_scene(self):
        book = json.loads(self.story.read_text())
        book["structure"]["telling"].extend([
            {"id": "start", "form": "summary", "point_ids": [], "job": "Raise a question."},
            {"id": "aside", "form": "explanation", "point_ids": [], "job": "Explain the delay.",
             "pause": {"after": "start", "question": "Who can play?", "resume_at": "end"}},
            {"id": "end", "form": "summary", "point_ids": [], "job": "Return to the concert."},
        ])
        self.story.write_text(json.dumps(book))
        self.run_check()
        book["structure"]["telling"][-1]["form"] = "explanation"
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)

    def test_pause_anchors_and_scene_details(self):
        root = self.root.parent / "concert"
        shutil.copytree(EXAMPLES / "concert", root)
        path = root / "story.json"
        original = path.read_text()
        for passage, key, value in [
            (1, "pause", {"after": "b01", "question": "Why?", "resume_at": "missing"}),
            (1, "pause", {"after": "b01", "question": " ", "resume_at": "b03"}),
            (0, "pause", {"after": "b01", "question": "Why?", "resume_at": "b03"}),
            (1, "detail_ids", ["d01"]),
            (2, "detail_ids", ["unknown"]),
            (0, "time_cue", 3),
        ]:
            with self.subTest(passage=passage, key=key, value=value):
                book = json.loads(original)
                book["structure"]["telling"][passage][key] = value
                path.write_text(json.dumps(book))
                self.run_check(root, valid=False)

    def test_reorder_revisit_and_stale_version_leave_originals_alone(self):
        book = json.loads(self.story.read_text())
        book["draft_version"] = "new-draft"
        telling = book["structure"]["telling"]
        telling.insert(0, dict(telling[2], id="flash", point_ids=["p03"], withhold="The outcome"))
        book["structure"]["planned_order"] = [item["id"] for item in reversed(telling)]
        self.story.write_text(json.dumps(book))
        before = {p: p.read_bytes() for p in self.root.rglob("*.json")}
        self.assertIn("s02", self.run_check())
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*.json")})

    def test_scope_can_start_with_just_an_assignment(self):
        book = json.loads(self.story.read_text())
        book["structure"].update(points=[], telling=[], scenes={}, climax_point=None,
                                 scope={"scale": "short", "focus": "How did the titles fit?",
                                        "basis": "A one-minute slot on local radio."})
        book.update(story={}, characters={}, defaults={}, checks=[], decisions=[])
        shutil.rmtree(self.root / "scenes")
        self.story.write_text(json.dumps(book))
        self.run_check()

    def test_unreported_moment_stays_tentative_when_the_budget_grows(self):
        root = self.root.parent / "rollback"
        shutil.copytree(EXAMPLES / "rollback", root)
        path = root / "story.json"
        book = json.loads(path.read_text())
        choice = {"reason": "Check what prompted the decision."}
        book["structure"]["scope"] = {
            "scale": "long", "focus": "How did the team decide?", "basis": "Feature assignment.",
            "choices": {"b01": choice},
        }
        for treatment in ("candidate", "hold", "scene", "summary", "explanation"):
            with self.subTest(treatment=treatment):
                choice["treatment"] = treatment
                path.write_text(json.dumps(book))
                self.run_check(root, valid=treatment in ("candidate", "hold"))

    def test_short_plan_preserves_the_outline_and_follow_up_questions(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*.json")}
        self.run_check()
        book = json.loads(self.story.read_text())
        arc = book["structure"]
        choices = arc["scope"]["choices"]
        self.assertEqual(sum(c["words"] for c in choices.values()), 750)
        scenes = {p["id"]: p["scene_id"] for p in arc["telling"] if p["form"] == "scene"}
        self.assertEqual(len(scenes), 3)
        self.assertEqual([sid for bid, sid in scenes.items()
                          if choices[bid]["treatment"] == "scene"], ["s03"])
        for bid, state in [("b03", "open"), ("b04", "answered")]:
            qid, = choices[bid]["question_ids"]
            self.assertEqual(book["reporting"][qid]["state"], state)
            self.assertTrue(any(row["subject"] == "scope" and qid in row["question_ids"]
                                for row in book["checks"]))
            scene = json.loads((self.root / "scenes" / scenes[bid] / "scene.json").read_text())
            self.assertTrue(any(qid in d.get("question_ids", []) for d in scene["details"]))
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*.json")})

    def test_subplot_follows_the_planned_reading_order_and_rejoins_the_story(self):
        book = json.loads(self.story.read_text())
        arc = book["structure"]
        arc["telling"].extend([
            {"id": "b06", "form": "summary", "point_ids": [], "job": "Lee looks for a stand."},
            {"id": "b07", "form": "summary", "point_ids": [], "job": "Only one fits."},
        ])
        arc["planned_order"] = ["b01", "b02", "b06", "b07", "b03", "b04", "b05"]
        line = {"id": "stand", "question": "Can Lee find a usable stand?",
                "passage_ids": ["b06", "b07"], "return_at": "b03",
                "effect": "Jo has a new way to raise the back row."}
        scope = arc["scope"] = {"scale": "long", "focus": "How did the display work?",
                                "basis": "Additional reporting on Lee.", "subplots": [line]}
        self.story.write_text(json.dumps(book))
        self.run_check()
        order = arc.pop("planned_order")
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)
        arc["planned_order"] = order
        for patch in [{"return_at": "b07"}, {"return_at": "missing"}, {"effect": ""},
                      {"question_ids": ["unknown"]}, {"passage_ids": []},
                      {"passage_ids": ["b07", "b06"]}, {"passage_ids": ["b06", "b06"]},
                      {"passage_ids": ["missing"]}, {"passage_ids": [[]]}]:
            with self.subTest(patch=patch):
                scope["subplots"] = [dict(line, **patch)]
                self.story.write_text(json.dumps(book))
                self.run_check(valid=False)
        scope["subplots"] = [line, line]
        self.story.write_text(json.dumps(book))
        self.run_check(valid=False)
        scope["subplots"] = [line]
        for bid, how in [("b03", "hold"), ("b06", "candidate")]:
            scope["choices"] = {bid: {"treatment": how, "reason": "Check again."}}
            self.story.write_text(json.dumps(book))
            self.run_check(valid=False)

    def test_bad_revisions_ids_sources_and_links(self):
        for path, keys, value in [
            (self.story, ["reporting"], []),
            (self.story, ["sources", "notes", "access"], " "),
            (self.story, ["reporting", "q01", "kind"], "guess"),
            (self.story, ["reporting", "q01", "source"], "unlisted A"),
            (self.story, ["reporting", "q01", "note"], None),
            (self.story, ["reporting", "q01", "question"], ""),
            (self.story, ["reporting", "q01", "next"], " "),
            (self.story, ["reporting", "q01", "state"], "verified"),
            (self.story, ["reporting", "q01", "finding"], "Assumed."),
            (self.story, ["decisions", 0, "question_ids"], ["unknown"]),
            (self.story, ["reporting", "q01", "state"], "unavailable"),
            (self.story, ["reporting", "q02", "finding"], []),
            (self.story, ["reporting", "q02", "evidence"], []),
            (self.story, ["reporting", "q02", "evidence"], ["missing note"]),
            (self.story, ["reporting", "q02", "evidence"], [None]),
            (self.story, ["characters", "jo", "question_ids"], ["unknown"]),
            (self.story, ["checks", 0, "question_ids"], ["unknown"]),
            (self.story, ["structure", "points", 3, "question_ids"], ["q01", "q01"]),
            (self.story, ["structure", "telling", 3, "question_ids"], ["missing"]),
            (self.scene, ["question_ids"], ["missing"]),
            (self.scene, ["details", 2, "question_ids"], "q01"),
            (self.scene, ["details", 2, "question_ids"], ["missing"]),
            (self.story, ["revision"], True),
            (self.story, ["story", "theme"], "A topic"),
            (self.story, ["story", "theme", "statement"], " "),
            (self.story, ["story", "theme", "basis"], None),
            (self.story, ["story", "theme", "form"], []),
            (self.story, ["story", "theme", "limit"], False),
            (self.story, ["story", "theme", "point_ids"], "p01"),
            (self.story, ["story", "theme", "point_ids"], ["p01", "p01"]),
            (self.story, ["story", "theme", "point_ids"], ["missing"]),
            (self.scene, ["theme_link", "reading"], ""),
            (self.scene, ["theme_link", "support"], []),
            (self.scene, ["theme_link", "support"], ["missing"]),
            (self.story, ["schema_version"], 2),
            (self.story, ["structure", "points", 1, "id"], "p01"),
            (self.story, ["structure", "points", 0, "phase"], "invented"),
            (self.story, ["structure", "climax_point"], "p01"),
            (self.story, ["structure", "telling", 0, "point_ids"], ["missing"]),
            (self.story, ["structure", "telling", 0, "scene_id"], "../other"),
            (self.story, ["structure", "planned_order"], ["b01", "b01"]),
            (self.story, ["structure", "scope"], None),
            (self.story, ["structure", "scope", "scale"], "unknown"),
            (self.story, ["structure", "scope", "target_words"], True),
            (self.story, ["structure", "scope", "target_words"], 0),
            (self.story, ["structure", "scope", "focus"], " "),
            (self.story, ["structure", "scope", "question_ids"], ["missing"]),
            (self.story, ["structure", "scope", "choices"], {"missing": {"treatment": "hold", "reason": "Later"}}),
            (self.story, ["structure", "scope", "choices", "b02", "treatment"], "scene"),
            (self.story, ["structure", "scope", "choices", "b02", "treatment"], "hold"),
            (self.story, ["structure", "scope", "choices", "b02", "words"], -2),
            (self.story, ["structure", "scope", "choices", "b03", "question_ids"], ["missing"]),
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
                try:
                    self.run_check(valid=False)
                finally:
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
