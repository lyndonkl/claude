# Launching the valuation and World Cup coordinators

These coordinators own the user conversation and dispatch a single layer of
workers. Start them as the main Claude Code session in the consumer workspace.
Their workflow requires both that conversation role and the declared specialist
allowlist; delegating them as workers is not the supported entry path.

| Installation | Valuation | World Cup |
|---|---|---|
| Plugin | `claude --agent thinking-frameworks-skills:valuation-orchestrator` | `claude --agent thinking-frameworks-skills:wc-director` |
| Manual agent/skill copies | `claude --agent valuation-orchestrator` | `claude --agent wc-director` |

An @-mention delegates work. A saved project prompt supplies task instructions.
Neither changes an existing session's main agent. Launch the coordinator first,
then provide the task or project prompt. Claude documents the
[`--agent` flag](https://code.claude.com/docs/en/cli-reference) and
[main-session Agent allowlists](https://code.claude.com/docs/en/sub-agents#restrict-which-subagents-can-be-spawned).

## Names and dispatch

`thinking-frameworks-marketplace` is the installation catalog.
`thinking-frameworks-skills` is the plugin's component namespace. The installation
ID is `thinking-frameworks-skills@thinking-frameworks-marketplace`; it is not an
agent name.

Both coordinators allow the manual and plugin-qualified forms of their existing
workers. For example, the valuation collector is `financial-data-collector`
manually or `thinking-frameworks-skills:financial-data-collector` in the plugin.
Use the registered name for your installation rather than guessing which copy
Claude selected. Avoid installing duplicate manual/plugin copies when comparing
the two modes.

The coordinator must make actual `Agent` calls, wait for results, and read the
requested artifacts. Missing capabilities or an unavailable worker produce a
blocked-stage report. A delegated coordinator returns the request and missing
inputs to its caller instead of starting its own orchestration loop.

World Cup workers remain deliberately flat. Claude supports nested subagents
subject to [depth and tool constraints](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents);
that does not require this repository to adopt nesting. Workers in this team do
not receive `Agent` access.

## Workspace prerequisites

- **Valuation:** start in the analysis project. Supply company, mode, currency,
  valuation date, and any available financial files. The coordinator collects
  missing mandate decisions before dispatch. Its existing validator command
  requires resolving `<repo>` to a checkout containing the finance scripts;
  installation alone does not replace that placeholder. Portable script-path
  improvements are a separate workstream.
- **World Cup:** start in the workspace containing the `footballfantasy/`
  directory referenced by the agents, including its project instructions,
  context/frameworks, current state, and selected prompt. Those project assets
  are not bundled in this repository. Report missing inputs before running the
  loop. The director presents a decision board and waits for the manager's
  actual choice before recording it; the manager performs game actions.

## Acceptance checks

For each installation mode in a fresh scratch workspace:

1. Confirm the coordinator and its worker names are registered in Claude's
   agent picker. Launch with the matching command above.
2. For valuation, supply a company and mode but omit a material mandate choice.
   Confirm the coordinator asks and waits without starting dependent stages.
3. After supplying a complete mandate and appropriate fixture inputs, inspect
   a real specialist dispatch and returned artifacts. Confirm the allowlist
   accepts the registered names. A launch message alone does not pass this check.
4. For World Cup, missing project context should produce a useful missing-input
   report. With a complete fixture workspace, verify worker dispatch and the
   board's STOP gate: no selected option or state update before a manager reply.

Offline frontmatter, name/reference, and plugin-inventory checks cover only
configuration. They do not prove live dispatch, conversation waiting, analytical
results, or game-workspace compatibility. Record the Claude version, installation
mode, tool trace, and fixture inputs when performing runtime acceptance.
