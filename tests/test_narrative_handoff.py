"""CLI regressions for narrative slot evidence and honest absence handling."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


VALIDATOR = Path(__file__).resolve().parents[1] / "skills/narrative-handoff-contract/resources/validate_architecture.py"


def architecture():
    """Synthetic 22-slot contract; source truth remains a separate semantic check."""
    return {
        "contract_version": "1.0",
        "run_header": {"model": "offline-fixture", "corpus_ref": "synthetic",
                       "timestamp": "2026-12-02T00:00:00Z", "claim_ids_consulted": [f"claim-{i}.md" for i in range(22)]},
        "frame_lock": {"unit": "events", "denominator": "all recorded events",
                       "window": "synthetic period", "population": "one synthetic subject",
                       "rejected_alternatives": [{"field": "window", "alternative": "one day", "why_rejected": "incomplete period"}]},
        "form": {"verdict": "story-narrative", "rung": 1, "failing_questions": []},
        "protagonist": {"type": "person"},
        "designing_principle": {"statement": "Trace the recorded sequence", "claims_excluded": ["x", "y", "z"]},
        "spine": {"abt": "synthetic ABT", "structure": "story", "spine_version": 1,
                  "runner_up": "chronicle", "boredom_permitted": "none"},
        "slots": [{"id": f"slot-{i}", "name": f"step-{i}", "status": "FILLED",
                   "evidence": [f"claim-{i}.md"], "warrant": "Documented sequence", "causal_tier": "L3"}
                  for i in range(22)],
        "scenes": [], "gaps": [], "dead_column": [],
        "hypothesis_diff": {"before": "synthetic hypothesis", "after": "same supported scope"},
    }


class NarrativeHandoffCliTests(unittest.TestCase):
    def run_validator(self, doc):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            corpus = root / "corpus"
            corpus.mkdir()
            for i in range(22):
                (corpus / f"claim-{i}.md").write_text(f"Synthetic source for step {i}.\n")
            path = root / "architecture.json"
            path.write_text(json.dumps(doc))
            return subprocess.run([sys.executable, str(VALIDATOR), str(path), "--strict",
                                   "--corpus-root", str(corpus), "--output-root", str(root / "output")],
                                  capture_output=True, text=True, timeout=10)

    def test_explanatory_plan_by_choice_needs_no_invented_gaps(self):
        doc = architecture()
        doc["form"] = {"verdict": "explanatory-narrative", "rung": 2, "failing_questions": [],
                       "downgrade_reason": "Readers want to understand binding schedules.",
                       "research_requests": []}
        doc["spine"].update(structure="explanatory narrative", runner_up="story narrative",
                            boredom_permitted="After each action raises a question.")
        doc["slots"] = doc["slots"][:5]
        for slot, label in zip(doc["slots"], ["Proof", "Approval rule", "Batch assigned",
                                             "Binding schedule", "Dispatch"]):
            slot["name"] = label
        result = self.run_validator(doc)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_fully_evidenced_22_slots_pass_strict_without_invented_absence(self):
        result = self.run_validator(architecture())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 error(s), 0 warning(s)", result.stdout)

    def test_filled_slot_without_evidence_still_fails(self):
        doc = architecture()
        doc["slots"][7]["evidence"] = []
        result = self.run_validator(doc)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("slot[slot-7]", result.stdout)
        self.assertIn("no evidence[]", result.stdout)

    def test_honest_absence_needs_disposition_and_may_have_no_evidence(self):
        doc = architecture()
        doc["slots"][7].update(status="ABSENT", evidence=[])
        result = self.run_validator(doc)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("ABSENT with no empty_slot_move", result.stdout)
        doc["slots"][7]["empty_slot_move"] = "DECLARE"
        result = self.run_validator(doc)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_strict_still_rejects_unrelated_warning(self):
        doc = architecture()
        del doc["spine"]["runner_up"]
        result = self.run_validator(doc)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("spine.runner_up", result.stdout)


if __name__ == "__main__":
    unittest.main()
