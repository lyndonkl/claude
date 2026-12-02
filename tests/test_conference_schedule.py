"""Offline regression cases for the bundled conference scheduler's feasibility gate."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/conf-schedule-optimization/resources/schedule.py"
DAY = "2030-06-01"


def event(identifier, start="10:00", end="11:00", room="A"):
    return {"id": identifier, "day": DAY, "start": start, "end": end, "room": room}


class ConferenceScheduleTests(unittest.TestCase):
    def run_schedule(self, events, forced=(), blacked_out=(), bounds=None, travel=None, bare_list=False,
                     profile_changes=None, affinities=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            documents = {
                "events": events if bare_list else {"events": events},
                "affinities": {item["id"]: [{"theme_id": "T1", "affinity": 1.0}] for item in events},
                "profile": {"point_estimate": {"T1": 0.9},
                            "objective_weights": {"interest": 1, "breadth": 0, "pacing": 0, "serendipity": 0},
                            "forced_in": list(forced), "blacked_out": list(blacked_out)},
                "config": {"dates": [DAY], "day_bounds": bounds if bounds is not None else {DAY: {"start": "10:00", "end": "14:00"}},
                           "travel_time_matrix": travel or {"default_minutes": 0}},
            }
            documents["profile"].update(profile_changes or {})
            if affinities is not None:
                documents["affinities"] = affinities
            command = [sys.executable, str(SCRIPT)]
            for name, document in documents.items():
                path = root / f"{name}.json"
                path.write_text(json.dumps(document))
                command.extend([f"--{name}", str(path)])
            # A bare output filename is a valid CLI path too.
            command.extend(["--out", "schedule.json"])
            result = subprocess.run(command, cwd=root, text=True, capture_output=True)
            output = root / "schedule.json"
            return result, json.loads(output.read_text()) if output.exists() else None

    def assert_blocked(self, result, output, message):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertIsNone(output)

    def test_overlapping_must_attends_do_not_produce_a_schedule(self):
        result, output = self.run_schedule([event("A"), event("B", "10:30", "11:30")], forced=["A", "B"])
        self.assert_blocked(result, output, "conflicts with another must-attend")

    def test_travel_is_checked_in_chronological_direction_for_must_attends(self):
        events = [event("first"), event("second", "11:05", "12:00", "B")]
        result, output = self.run_schedule(events, forced=["first", "second"],
                                           travel={"default_minutes": 0, "overrides": {"A|B": 10, "B|A": 0}})
        self.assert_blocked(result, output, "travel time")
        result, output = self.run_schedule(events, forced=["first", "second"],
                                           travel={"default_minutes": 0, "overrides": {"A|B": 5, "B|A": 10}})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(output["selections"]), 2)

    def test_unknown_or_contradictory_required_ids_block(self):
        for forced, blackouts, message in [(["missing"], [], "unknown event IDs"),
                                            (["A"], ["A"], "both required and blacked out")]:
            with self.subTest(forced=forced, blackouts=blackouts):
                self.assert_blocked(*self.run_schedule([event("A")], forced, blackouts), message)

    def test_missing_invalid_or_reversed_times_are_not_invented(self):
        for start, end in [("10:00", None), ("25:00", "26:00"), ("11:00", "10:00")]:
            with self.subTest(start=start, end=end):
                result, output = self.run_schedule([event("A", start, end)])
                self.assert_blocked(result, output, "event A")

    def test_configured_bounds_filter_candidates_and_bound_free_time(self):
        result, output = self.run_schedule([event("early", "09:00", "09:30"), event("A")])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([row["event_id"] for row in output["selections"]], ["A"])
        self.assertEqual(output["free_blocks"], [{"day": DAY, "start": "11:00", "end": "14:00", "purpose": "meal"}])
        self.assert_blocked(*self.run_schedule([event("early", "09:00", "09:30")], forced=["early"]),
                            "outside configured day bounds")

    def test_a_day_with_no_selections_still_reports_its_free_block(self):
        result, output = self.run_schedule([event("A")], blacked_out=["A"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(output["selections"], [])
        self.assertEqual(output["free_blocks"], [{"day": DAY, "start": "10:00", "end": "14:00", "purpose": "break"}])

    def test_duplicate_ids_and_negative_travel_do_not_pass_feasibility(self):
        self.assert_blocked(*self.run_schedule([event("A"), event("A")]), "distinct")
        self.assert_blocked(*self.run_schedule([event("A")], travel={"default_minutes": -1}), "non-negative")

    def test_missing_or_reversed_day_bounds_block(self):
        for bounds in [{}, {DAY: {"start": "14:00", "end": "10:00"}}]:
            with self.subTest(bounds=bounds):
                self.assert_blocked(*self.run_schedule([event("A")], bounds=bounds), "day_bounds")

    def test_bare_event_list_is_supported(self):
        result, output = self.run_schedule([event("A")], bare_list=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(output["selections"][0]["event_id"], "A")

    def test_swap_rechecks_travel_between_retained_events(self):
        events = [event("P", "08:30", "08:50", "P"), event("A", "09:00", "10:00", "A"),
                  event("B", "10:05", "11:00", "B"), event("C", "11:05", "12:00", "C"),
                  event("E", "08:00", "08:30", "E")]
        result, output = self.run_schedule(
            events, bounds={DAY: {"start": "08:00", "end": "14:00"}},
            travel={"default_minutes": 0, "overrides": {"A|C": 100, "E|B": 300, "E|P": 30}},
            profile_changes={"point_estimate": {"T1": 0.9, "T2": 0.8},
                             "objective_weights": {"interest": 0, "breadth": 1, "pacing": 0, "serendipity": 0}},
            affinities={item["id"]: [{"theme_id": "T2" if item["id"] == "E" else "T1", "affinity": 1}]
                        for item in events})
        self.assertEqual(result.returncode, 0, result.stderr)
        # A tempting breadth improvement drops P and B, exposing A->C: its
        # 65-minute gap cannot satisfy the configured 100-minute transfer.
        selected = [row["event_id"] for row in output["selections"]]
        self.assertEqual(selected, ["P", "A", "B", "C"])


if __name__ == "__main__":
    unittest.main()
