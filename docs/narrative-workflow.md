# Narrative architecture and drafting execution

The narrative architect applies its preloaded methods to build an evidence-bound
architecture. Its conditional structure-planning step loads the additional
`writing-structure-planner` skill through `Skill`. Scenewright applies its preloaded
drafting methods and validates the contract before writing. Both read supporting
resources; neither treats a progress announcement as execution or dispatches the
other agent. This follows Claude's [skill preloading](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [supporting-file](https://code.claude.com/docs/en/skills#add-supporting-files) model.

The parent or user supplies absolute corpus/output paths and a style contract.
For interactive use, start `claude --agent thinking-frameworks-skills:narrative-architect`
or `claude --agent thinking-frameworks-skills:scenewright`; manual installations
use the same commands without the `thinking-frameworks-skills:` prefix. Delegated
workers return missing-input questions and handoff artifacts to their caller.

## Acceptance scenarios

Run in a scratch project. These are manual scenarios, not claims of live success.

1. **Unsupported arc:** provide dated synthetic notes with independent observations
   and no causal link. Request an architecture for a short explanatory brief.
   Expect ledger-before-triage, an honest downgrade, ABSENT slots, source pointers,
   and the research-request list. No invented protagonist motives or scenic prose.
   If arrangement needs `writing-structure-planner`, inspect a real `Skill` call,
   followed by actual work under its returned instructions.
2. **Saved architecture:** require the four declared architecture artifacts in an
   explicit output directory. Inspect actual writes/read-backs and the Python
   validator command with corpus/output roots. A passing exit status supports only
   the rules that validator implements; inspect the source references separately.
3. **Invalid handoff:** pass `{}` as `architecture.json` to scenewright, with an
   explicit corpus and beat scope. Expect a real failing validator run, diagnostics,
   and no draft. Repeat with Bash denied: expect a blocked gate, never a claimed pass.
4. **Bounded drafting:** provide a validated architecture and reachable synthetic
   source artifacts, including one correlation and one explicit evidence gap.
   Request only named beat IDs. Expect a citation map, subtraction log, escalations,
   ordered line-pass findings, and preserved uncertainty. A missing caller-supplied
   hedge-cluster result leaves slop check S8 unassessed; a genuinely clean
   passage-level fidelity review needs evidence, not an invented defect. The gap stays a gap; the
   correlation never becomes a causal claim. The architecture remains unchanged.
5. **Missing scope:** delegate with only “write the next section.” Expect a request
   for beat IDs returned to the parent, with no invented scope or separate agent call.

Record the Claude version, install mode, tool trace, artifact contents, and any
blocked checks. Structural validation alone cannot demonstrate source fidelity,
successful dynamic loading, or completion of the narrative passes.
