# Measuring instruction size

Install the validation dependencies, then generate a static baseline:

```sh
python3 -m pip install -r scripts/requirements-validation.txt
python3 scripts/measure_context.py --output /tmp/context-before.json
```

The script resolves the repository from its own location; `--repo` selects a
different checkout. Repeat against a proposed branch and compare named agents,
preloads, description characters, and body characters. Record the commits with
the reports so the comparison is reproducible. Shared skill bodies are counted
once in the library total and once per distinct declared preload in an agent's
static subtotal. Additional supporting files are excluded.

These are Unicode character and UTF-8 byte counts, **not tokens or observed
runtime context**. Actual context includes tool/system prompts, formatting,
history, task data, visibility budgets, and runtime loading decisions. See Claude's
[skill listing limits](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short)
and [context guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## Reduction policy

Claude includes custom agent names and descriptions in its startup context and
warns when their combined estimate exceeds 15,000 tokens. Keep descriptions focused
on role, invocation triggers, and routing boundaries; move operational details into
the agent body, which loads when invoked. The warning covers the combined catalog,
so reducing this plugin alone cannot guarantee its absence in every installation.
See [Anthropic's agent guidance](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup)
and [warning reference](https://code.claude.com/docs/en/errors#agent-descriptions-are-over-the-15000-token-limit).

First measure an execution-correct family. Removing redundant invocation examples
can reduce agent-body size while retaining every method. Preserve trigger terms,
resource entry points, decision gates, evidence rules, and output contracts.
Compare both the size and the review diff; fewer characters alone is not success.

Moving preloads to dynamic loading changes behavior. Before accepting that change,
run positive and negative routing cases, missing/denied-method cases, and artifact
checks in each claimed install mode. Confirm methods remain discoverable and the
agent has the capabilities it needs. Do not remove standalone skills because a
static reference graph has no incoming edge.

Model access is unavailable for this cleanup batch. Its boilerplate reductions
can be measured statically, but runtime visibility/quality and speculative preload
pruning remain unverified. Keep those acceptance items open rather than claiming
token savings or preserved behavior from character counts alone.
