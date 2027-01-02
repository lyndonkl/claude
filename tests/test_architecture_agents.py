"""Check both installation modes and the architecture team's write boundary."""
from pathlib import Path
import re
import tomllib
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
        self.assertEqual({x.strip() for x in group[1].split(",") if x.strip()},
                         {"Read", "Write", "Bash", "AskUserQuestion", "Skill"})
        self.assertEqual(guide["skills"], ["architecture-study"])
        for name in names:
            self.assertEqual(agent(name)["name"], name)

    def test_mapping_and_review_workers_receive_only_the_read_tool(self):
        for name in ("architecture-cartographer", "architecture-reviewer"):
            with self.subTest(name=name):
                definition = agent(name)
                self.assertEqual({x.strip() for x in definition["tools"].split(",")},
                                 {"Read"})
                self.assertEqual(definition["skills"], ["architecture-contracts"])

    def test_native_advisors_disable_unneeded_capabilities(self):
        for name in ("architecture-guide", "architecture-cartographer", "architecture-reviewer"):
            with self.subTest(name=name):
                port = AGENTS.parent / ".codex/agents" / f"{name}.toml"
                config = tomllib.loads(port.read_text(encoding="utf-8"))
                self.assertEqual(config["features"], {"shell_tool": False, "apps": False,
                                                     "memories": False, "request_permissions_tool": False})
                self.assertNotIn("preloaded", config["developer_instructions"])
                self.assertNotIn("Bash", config["developer_instructions"])
                self.assertNotIn("permissionMode", agent(name))
                self.assertNotIn("memory", agent(name))

    def test_portable_skills_without_implicit_tool_grants(self):
        root = AGENTS.parent / "skills"
        for method in ("study", "history", "contracts", "views", "redesign"):
            name = f"architecture-{method}"
            with self.subTest(name=name):
                text = (root / name / "SKILL.md").read_text(encoding="utf-8")
                front = yaml.safe_load(text.split("---", 2)[1])
                self.assertEqual(set(front), {"name", "description"})
                self.assertEqual(front["name"], name)
                self.assertIn(name, (AGENTS / "architecture-guide.md").read_text(encoding="utf-8"))
