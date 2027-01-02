"""Negative controls for native discovery inputs and source/skill drift."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_codex_agents import validate


class CodexAgentValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "agents" / "reviewer.md"
        self.source.parent.mkdir()
        self.source.write_text("---\nname: reviewer\nskills: check-evidence\n---\nReview supplied evidence.\n")
        skill = self.root / "skills" / "check-evidence" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("Check the actual evidence.\n")
        self.port = self.root / ".codex" / "agents" / "reviewer.toml"
        self.port.parent.mkdir(parents=True)
        self.write_port()

    def write_port(self, *, name="reviewer", body="Read check-evidence and return findings.",
                   skills=None, extra=""):
        required = ["check-evidence"] if skills is None else skills
        self.port.write_text(
            "# source: agents/reviewer.md\n"
            f"# source_sha256: {hashlib.sha256(self.source.read_bytes()).hexdigest()}\n"
            f"# required_skills: {json.dumps(required)}\n"
            f"name = {json.dumps(name)}\n"
            'description = "Review evidence for the caller."\n'
            f"developer_instructions = {json.dumps(body)}\n" + extra
        )

    def test_valid_native_definition_and_declared_skill_parity(self):
        self.assertEqual(validate(self.root), [])

    def test_only_explicit_feature_reductions_are_accepted(self):
        self.write_port(extra="[features]\nshell_tool = false\napps = false\n")
        self.assertEqual(validate(self.root), [])
        for flag in ("shell_tool = true", "apps = 0", 'memories = "false"',
                     "unknown = false", "plugins = false\nrequest_permissions_tool = true"):
            with self.subTest(flag=flag):
                self.write_port(extra=f"[features]\n{flag}\n")
                self.assertTrue(validate(self.root))

    def test_missing_port_only_allowed_during_explicit_partial_review(self):
        self.port.unlink()
        self.assertTrue(validate(self.root))
        self.assertEqual(validate(self.root, allow_partial=True), [])

    def test_unknown_runtime_keys_and_claude_preload_arrays_are_rejected(self):
        for extra in ['skills = ["check-evidence"]\n', 'tools = ["Read"]\n',
                      'sandbox_mode = "read-only"\n', 'misspelled = true\n']:
            with self.subTest(extra=extra):
                self.write_port(extra=extra)
                self.assertTrue(validate(self.root))

    def test_source_drift_requires_actual_port_review(self):
        self.source.write_text(self.source.read_text() + "New approval boundary.\n")
        self.assertTrue(any("source changed" in error for error in validate(self.root)))

    def test_comment_parity_does_not_replace_runtime_skill_instructions(self):
        self.write_port(body="Return findings.")
        self.assertTrue(any("absent from runtime" in error for error in validate(self.root)))

    def test_missing_or_changed_skill_bindings_fail(self):
        self.write_port(skills=[])
        self.assertTrue(validate(self.root))
        self.write_port()
        (self.root / "skills" / "check-evidence" / "SKILL.md").unlink()
        self.assertTrue(validate(self.root))

    def test_role_identity_and_duplicate_toml_keys_fail(self):
        self.write_port(name="different-role")
        self.assertTrue(validate(self.root))
        self.write_port(extra='name = "second-name"\n')
        self.assertTrue(validate(self.root))

    def test_unsupported_agent_launch_does_not_survive_port(self):
        for command in ["claude --agent reviewer", "codex --agent reviewer", "@agent-reviewer"]:
            with self.subTest(command=command):
                self.write_port(body="Read check-evidence. Run " + command)
                self.assertTrue(validate(self.root))


if __name__ == "__main__":
    unittest.main()
