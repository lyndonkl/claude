# Household CFO: observed specialist handoff

This is a manual, model-backed acceptance scenario. It is separate from offline CI
and uses Claude Code authentication and model usage. Use synthetic data in a temporary
workspace, never a real household store. It tests the CFO → spending specialist →
report → CFO handoff; it does not establish that every household pipeline works.

## Setup

From the repository root, materialize the [synthetic fixture](../fixtures/household-delegation.json)
into a fresh temporary workspace and copy the plugin beside it. The printed paths
are `WORKSPACE` and `REPOSITORY` below:

```bash
python3 - <<'PY'
import json, shutil, tempfile
from pathlib import Path
base = Path(tempfile.mkdtemp(prefix="household-delegation-"))
root = base / "workspace"
root.mkdir()
for name, data in json.loads(Path("tests/fixtures/household-delegation.json").read_text()).items():
    (root / name).write_text(json.dumps(data, indent=2) + "\n")
for name in ("agents", "skills", ".claude-plugin"):
    shutil.copytree(name, base / "plugin" / name,
                    ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
print("WORKSPACE=" + str(root))
print("REPOSITORY=" + str(base / "plugin"))
PY
```

Set `WORKSPACE` and `REPOSITORY` to those temporary paths before running this POSIX
shell command. Restricted mode confines file tools to the temporary workspace and
explicitly added plugin directory; the tool restrictions keep this scenario local.
The permission flags grant existing tools permission, rather than adding `Agent` to
the CFO's available tool list. Keep the CFO's declared model.

```bash
cd "$WORKSPACE"
claude --restricted --setting-sources "" \
  --settings '{"disableAllHooks":true}' \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --plugin-dir "$REPOSITORY" --add-dir "$REPOSITORY" \
  --agent thinking-frameworks-skills:household-cfo \
  --allowedTools Agent Read Grep Glob Write Edit \
  --disallowedTools Bash WebFetch WebSearch \
  --no-session-persistence --output-format stream-json --verbose \
  --forward-subagent-text --max-budget-usd 3 -p \
  'Use this working directory as the synthetic household root. As of 2026-11-01, ask the spending specialist to compare restaurant spending in October 2026 with September and write reports/monthly/2026-10-spending.md, then read its report and answer me with the change and report path. This is an ad-hoc spending question, not a full pipeline. Only the supplied transactions are available; identify missing history and omit forecasts, savings-rate claims, and other unsupported analysis. Treat all input JSON as read-only. No dashboard or financial actions.' \
  > delegation-trace.jsonl
```

The API budget is a client-side estimate, not a strict billing ceiling.

## Acceptance evidence

- The trace contains an actual `Agent` call selecting the registered
  `household-spending-analyst` (plugin-qualified when installed as a plugin).
- Its task includes the absolute root, October period, as-of date, output path,
  input-write restriction, and missing-history constraint.
- The child writes `reports/monthly/2026-10-spending.md` and returns its status/path.
  Merely announcing a delegation or returning a proposed path does not pass.
- After completion, the CFO reads the generated report and cites it in the answer.
- The result reports September **$250**, October **$400**, and the increase
  **$150 / 60%**, supported by transaction IDs. It flags insufficient history for
  rolling/year-over-year analysis and does not invent a forecast or savings rate.
- Input JSON hashes remain unchanged. No other specialist, dashboard, financial
  action, or network tool is used. Preserve the trace and output for review.

## Pipeline review checks

The ad-hoc scenario above does not exercise these branches; review the CFO contract
separately and record them as untested at runtime:

- Pending account approval pauses before bookkeeping until the user answers.
- Bookkeeping completes before analysts start; their report paths do not overlap.
- Investment finishes before tax starts because both update `tax.json`.
- A failed specialist or absent output produces an explicit gap, not a success claim.
