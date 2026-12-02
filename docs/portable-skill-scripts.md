# Running bundled scripts from a consumer project

The shell's current directory is normally the consumer project, not a skill
folder. Before executing an example, resolve `SKILL_DIR` to the absolute
directory containing that skill's installed `SKILL.md`, then check that the
requested resource exists. Use the same Python interpreter in which any required
packages were installed. Do not search for a maintainer's private checkout.

```sh
SKILL_DIR="/absolute/path/to/installed/skills/narrative-handoff-contract"
python3 "$SKILL_DIR/resources/validate_architecture.py" "/absolute/project/architecture.json" \
  --corpus-root "/absolute/project/corpus" --output-root "/absolute/project/output"
```

`SKILL_DIR` is an explicitly assigned shell variable in these examples, not a
global setting. For a different skill, resolve and assign that skill's directory.
Claude's documented `${CLAUDE_SKILL_DIR}` substitution can provide the path in
skill content when supported by the loading mode; an ordinary terminal does not
automatically define it. If unavailable, use the loader/caller's actual installed
path or ask for it. See the official
[substitution reference](https://code.claude.com/docs/en/skills#available-string-substitutions).

Input/output paths belong to the consumer workspace. Quote them, use absolute
paths for delegated work, and write generated files outside the installed skill
tree. Relative example payloads such as `payload.json` resolve from the caller's
current directory. Angle-bracket arguments are documentation placeholders and
must be replaced before execution. A missing script or dependency is a blocked
step, not a reason to invent results. Supporting Markdown files do not acquire
shell variables merely because they were read.

Offline acceptance: invoke a bundled script by a quoted absolute path from an
unrelated scratch directory (including a path with spaces), inspect its exit
status and output, and confirm the installed source tree is unchanged. This tests
path portability; it does not establish a successful Claude model workflow.
