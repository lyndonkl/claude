"""Check both installation modes and the architecture team's write boundary."""
from pathlib import Path
import re
import unittest

import yaml


AGENTS = Path(__file__).resolve().parents[1] / "agents"


def agent(name):
    source = (AGENTS / f"{name}.md").read_text(encoding="utf-8")
    return yaml.safe_load(source.split("---", 2)[1])


class ArchitectureTeamTests(unittest.TestCase):
    def test_coordinator_can_dispatch_the_same_roles_in_both_modes(self):
        guide = agent("architecture-guide")
        names = {"architecture-cartographer", "architecture-reviewer",
                 "abstraction-coach", "cognitive-design-architect"}
        group = re.fullmatch(r"([^()]*)Agent\(([^()]+)\)", guide["tools"])
        self.assertIsNotNone(group)
        self.assertEqual({x.strip() for x in group[2].split(",")},
                         names | {f"thinking-frameworks-skills:{name}" for name in names})
        self.assertTrue({"Write", "Bash"} <= {x.strip() for x in group[1].split(",")})
        self.assertEqual(set(guide["skills"]),
                         {"architecture-history", "architecture-views", "architecture-contracts"})
        for name in names:
            self.assertEqual(agent(name)["name"], name)

    def test_mapping_and_review_workers_only_read_supplied_material(self):
        for name in ("architecture-cartographer", "architecture-reviewer"):
            with self.subTest(name=name):
                definition = agent(name)
                self.assertEqual({x.strip() for x in definition["tools"].split(",")},
                                 {"Read", "Grep", "Glob"})
                self.assertEqual(definition["skills"], ["architecture-contracts"])
