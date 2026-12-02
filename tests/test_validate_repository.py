import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_repository import EXCEPTIONS, validate


class RepositoryValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.tracked = set()
        self.skill = "skills/example/SKILL.md"
        self.agent = "agents/guide.md"
        self.write(self.skill, "---\nname: example\ndescription: A useful skill\n---\n# Workflow\n")
        self.write(self.agent, "---\nname: guide\ndescription: A guide\nskills: example\n---\nApply the skill.\n")

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")
        self.tracked.add(path)

    def errors(self):
        return "\n".join(validate(self.root, self.tracked))

    def test_existing_metadata_forms_and_future_fields_remain_valid(self):
        for refs in ("example", "[example]", "\n  - example", "[]"):
            with self.subTest(refs=refs):
                self.write(self.agent, f"---\nname: guide\ndescription: >\n  A guide\nskills: {refs}\nfuture-field: true\n---\nBody\n")
                self.assertEqual(self.errors(), "")

    def test_bad_metadata_is_reported_with_its_file(self):
        for content, message in (
            ("No frontmatter", "missing or unclosed"),
            ("---\nname: [\n---\n", "invalid frontmatter"),
            ("---\n- example\n---\n", "must be a mapping"),
            ("---\nname: example\nname: example\ndescription: test\n---\n", "duplicate YAML key"),
            ("---\nname: wrong\ndescription: test\n---\n", "name must match"),
            ("---\nname: example\ndescription: false\n---\n", "description must be"),
        ):
            with self.subTest(message=message):
                self.write(self.skill, content)
                self.assertIn(self.skill, self.errors())
                self.assertIn(message, self.errors())

    def test_missing_skill_preload_and_missing_entry_point_fail(self):
        self.write(self.agent, "---\nname: guide\ndescription: Guide\nskills: example, absent\n---\n")
        self.write("skills/absent/resources/template.md", "Template")
        self.assertIn("unknown preloaded skill 'absent'", self.errors())
        self.assertIn("skills/absent/SKILL.md: missing tracked", self.errors())
        self.write(self.agent, "---\nname: guide\ndescription: Guide\nskills: [12]\n---\n")
        self.assertIn("skills must be a list of names", self.errors())

    def test_skill_description_limits_apply_to_decoded_metadata_only(self):
        for description, valid in (("é" * 1024, True), ("é" * 1025, False)):
            with self.subTest(length=len(description)):
                self.write(self.skill, f"---\nname: example\ndescription: {json.dumps(description)}\n---\nBody\n")
                if valid:
                    self.assertEqual(self.errors(), "")
                else:
                    self.assertIn(self.skill + ": skill description exceeds 1024", self.errors())
        self.write(self.skill, "---\nname: example\ndescription: >-\n  Emits signals.\n  Use for exports.\n---\nBody\n")
        self.write(self.agent, "---\nname: guide\ndescription: " + "a" * 1025 + "\n---\nBody\n")
        self.assertEqual(self.errors(), "")

    def test_skill_description_tags_and_filename_placeholders(self):
        for description in ("Emits <signal>data</signal>", "Writes signals/<type>.md", '<x:signal kind="daily"/>',
                            "Processes <évidence>facts</évidence>", "Contains </signal>", '<signal note="x > y"/>'):
            with self.subTest(description=description):
                self.write(self.skill, f"---\nname: example\ndescription: {json.dumps(description)}\n---\nBody\n")
                self.assertIn(self.skill + ": skill description must not contain XML", self.errors())
        for description in ("Writes signals/{type}.md when p < 0.05", "Calculates p <n and n> 0"):
            self.write(self.skill, f"---\nname: example\ndescription: {json.dumps(description)}\n---\nBody can use <inputs> and <type>.\n")
            self.assertEqual(self.errors(), "")

    def test_reserved_skill_names_are_reported(self):
        for name in ("claude-tools", "anthropic-helper"):
            with self.subTest(name=name):
                path = f"skills/{name}/SKILL.md"
                self.write(path, f"---\nname: {name}\ndescription: Example\n---\nBody\n")
                self.assertIn(path + ": skill name contains a reserved word", self.errors())
                self.tracked.remove(path)

    def test_agent_model_and_tool_types_without_rewriting_rules(self):
        for field in ("model: false", "model: []", "model: ''", "tools: false", "tools: {Read: true}",
                      "tools: [Read, 7]", "disallowedTools: [null]"):
            with self.subTest(field=field):
                self.write(self.agent, f"---\nname: guide\ndescription: Guide\n{field}\n---\nBody\n")
                self.assertIn(self.agent + ": " + field.split(":")[0] + " must be", self.errors())
        for fields in ("tools: Read, Agent(worker-a, worker-b)",
                       "tools: [Read, 'Agent(worker-a, worker-b)']\ndisallowedTools: [Bash]",
                       "tools: []\nmodel: inherit", "tools: ''\nmodel: claude-opus-5-5"):
            with self.subTest(fields=fields):
                self.write(self.agent, f"---\nname: guide\ndescription: Guide\n{fields}\n---\nBody\n")
                self.assertEqual(self.errors(), "")

    def test_agent_names_reject_runtime_reserved_shapes(self):
        for name in ("-guide", "plugin:guide"):
            with self.subTest(name=name):
                path = f"agents/{name}.md"
                self.write(path, f"---\nname: {name}\ndescription: Guide\n---\nBody\n")
                self.assertIn(path + ": agent name must be", self.errors())
                self.tracked.remove(path)

    def test_real_resource_paths_reference_links_and_images(self):
        self.write("skills/example/resources/guide (draft).md", "Guide")
        self.write("README.md", "[guide][ref]\n\n[ref]: <skills/example/resources/guide (draft).md>\n\n"
                   "![image](skills/example/resources/guide%20%28draft%29.md)\n"
                   "[folder](skills/example/resources/)\n[anchor](#section)\n"
                   "[query](skills/example/resources/guide%20%28draft%29.md?raw=1#details)\n")
        self.assertEqual(self.errors(), "")
        self.tracked.remove("skills/example/resources/guide (draft).md")
        self.assertIn("missing tracked link target", self.errors())

    def test_q03_path_regression_and_case_mismatch_fail(self):
        self.write("skills/example/resources/methodology.md", "Details")
        path = "skills/example/resources/template.md"
        self.write(path, "[details](../methodology.md)")
        self.assertIn(path + ":1: missing tracked", self.errors())
        self.write(path, "[details](Methodology.md)")
        self.assertIn("missing tracked", self.errors())
        self.write(path, "[details](methodology.md)")
        self.assertEqual(self.errors(), "")
        (self.root / "skills/example/resources/methodology.md").unlink()
        self.assertIn("missing tracked", self.errors())

    def test_documentation_examples_are_not_live_links(self):
        self.write("README.md", "`[inline](absent.md)`\n\n```md\n[example](absent.md)\n```\n\n"
                   "    [indented](absent.md)\n\n[web](https://example.com/missing)\n"
                   "[home](~/workspace/input.md)\n[absolute](/workspace/input.md)\n")
        self.assertEqual(self.errors(), "")

    def test_exceptions_are_narrow_and_cannot_go_stale(self):
        self.write("README.md", "[input](external/input.md)")
        self.write(EXCEPTIONS, json.dumps([dict(path="README.md", target="external/input.md", reason="External workspace")]))
        self.assertEqual(self.errors(), "")
        self.write("skills/example/resources/notes.md", "[input](external/input.md)")
        self.assertIn("notes.md:1: missing tracked", self.errors())
        self.write("README.md", "No external input needed")
        self.assertIn("unused exception", self.errors())
        self.write(EXCEPTIONS, "{broken")
        self.assertIn("invalid exception configuration", self.errors())

    def test_bracketed_template_reference_placeholder(self):
        self.write("README.md", "[Early signal]: [Target]\n\nUse [Early signal].\n")
        self.assertIn("'%5BTarget%5D'", self.errors())
        self.write(EXCEPTIONS, json.dumps([dict(path="README.md", target="%5BTarget%5D", reason="Template field")]))
        self.assertEqual(self.errors(), "")

    def test_retired_readability_assets_and_registration_fail(self):
        self.write(".claude-plugin/plugin.json", '{"hooks": "python readability_hook.py"}')
        self.assertIn("reference to retired readability", self.errors())
        self.write(".claude-plugin/plugin.json", '{"name": "example"}')
        self.write("hooks/unrelated.py", "# Another hook is allowed\n")
        self.assertEqual(self.errors(), "")
        self.write("skills/readability-check/SKILL.md", "---\nname: readability-check\ndescription: Retired\n---\n")
        self.assertIn("retired readability asset", self.errors())

    def test_invalid_manifest_fails(self):
        self.write(".claude-plugin/plugin.json", "{broken")
        self.assertIn("invalid JSON manifest", self.errors())

    def test_cli_exit_status_and_untracked_file_boundary(self):
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        command = [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts/validate_repository.py"), "--root", str(self.root)]
        self.write("local-notes.md", "[private](absent.md)")
        good = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(good.returncode, 0, good.stderr)
        self.write(self.skill, (self.root / self.skill).read_text() + "[broken](absent.md)\n")
        bad = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("missing tracked link target", bad.stderr)


if __name__ == "__main__":
    unittest.main()
