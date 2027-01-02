# Runtime dependencies and script locations

Installing this plugin copies instructions and bundled resources; it does not
install Python packages, PDF converters, or model weights. Install only the
dependencies for the workflow you intend to run, in a project-owned environment.

| Workflow | Required for the bundled script | Optional path / limitation |
|---|---|---|
| [Architecture history](../skills/architecture-history/SKILL.md) | Git, Python 3.12 with SQLite and `jsonschema>=4.18,<5` | Use a private database outside the checkout. No server required. |
| Finance calculators and their selftests | Python standard library | Historical examples do not fetch current data |
| Narrative architecture validator | Python standard library | Reads the supplied architecture and corpus paths |
| Conference schedule optimizer | Python standard library | No external packages or solver required |
| Conference embedding/clustering | NumPy, sentence-transformers, umap-learn, hdbscan, scikit-learn | The skill also defines an LLM-reasoned fallback; the script does not generate that fallback itself |
| Markdown-to-PDF | The converter selected in that skill (for example Pandoc plus a PDF engine) | See the [skill's setup options](../skills/markdown-to-pdf/SKILL.md); not required for other workflows |
| Knowledge reconstruction | pypdf, xlrd for `.xls`, openpyxl for `.xlsx` | Maintainer tooling; not needed to use finance agents |
| Repository validation | [Pinned validation requirements](../scripts/requirements-validation.txt) | Separate from runtime dependencies |

## Conference environment

Resolve `SKILLS_ROOT` to the absolute directory containing the installed skill
folders (manual install or plugin cache). Keep the environment and outputs in
your consumer project, outside the installed plugin:

```sh
SKILLS_ROOT="/absolute/path/to/installed/skills"
python3 -m venv .venv-conference
.venv-conference/bin/python "$SKILLS_ROOT/conf-schedule-optimization/resources/schedule.py" --help
```

For the optional embedding path, install
`conf-theme-clustering/resources/requirements.txt` using the same interpreter.
These requirement lists describe direct imports, not a locked or universally
tested dependency matrix. Record `python --version` and `pip freeze` with a run
when reproducibility matters. Do not silently install packages as part of review.

The clustering model may download weights on its first run. A missing library
produces exit code 3 and an installation hint. If installation/network/model
loading is unavailable, report that condition; use the skill's documented
LLM-reasoned method only when it is available and acceptable for the task. Record
`method: "llm-reasoned"` and its stability limitation. Do not label a reasoning
fallback as an embedding run. The scheduler itself uses only the Python standard
library and needs no package installation.

## Consumer paths versus installed resources

Resolve script paths from the selected skill's installed directory, not the
shell's current directory. Quote paths. Keep payload and output paths rooted in
the caller's project; do not write into a plugin cache. If a script or interpreter
is missing, name it and stop that step instead of guessing a local checkout.

Claude documents `${CLAUDE_SKILL_DIR}` substitution in skill content. When that
value is unavailable in a particular loading mode/version, use the actual skill
directory supplied by the loader or caller. It is not an environment variable
that an arbitrary terminal command can assume exists. See the official
[skill substitutions](https://code.claude.com/docs/en/skills#available-string-substitutions).
