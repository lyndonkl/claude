# Cleanup batch review index

This is the single review index for the November 30, 2026 cleanup batch.
Every PR requires maintainer approval and merge. Auto-merge is disabled.
The table is being filled as the parallel tracks finish; a planned row is not a
claim that its implementation or checks are complete.

## Review and merge order

Independent PRs can be reviewed concurrently. Merge the prerequisites named in
each row before its dependent PR. For a stacked PR, merge the parent first, then
retarget the child to main and verify that its diff and checks still cover only
the intended change. No force-push or automatic merge is required by this plan.

| Track | PR / state | Prerequisite | Review question |
|---|---|---|---|
| Scientific writing | [#98](https://github.com/lyndonkl/claude/pull/98), ready | None | Does the editor execute methods and preserve evidence? |
| Design and forecasting | [#101](https://github.com/lyndonkl/claude/pull/101), ready | None | Are preloaded methods performed with honest capability limits? |
| Runtime dependencies | [#100](https://github.com/lyndonkl/claude/pull/100), ready | None | Are required and optional dependencies explicit? |
| Narrative and Substack | In progress | Family execution before related onboarding | Do methods execute and external inputs resolve? |
| Biostat, MLB, World Cup | In progress | Family execution before related onboarding | Are workspace prerequisites and advisory boundaries preserved? |
| Household and conference | In progress | None | Do loaded methods and delegated workers have distinct contracts? |
| Skill construction and other specialists | In progress | None | Are approval gates and required artifacts observable? |
| Script portability and finance checks | In progress | Runner before CI integration | Do calls work outside the skill directory and fail honestly? |
| Knowledge tools and finance data | In progress | None | Are rebuild inputs and fixture vintages explicit? |
| Context measurement | In progress | Measurement before any tuning | Is any reduction measured without hiding changed behavior? |
| Attribution | In progress | Maintainer chooses license separately | Is source provenance recorded without inventing license grants? |
| Integration and release | Planned | All selected runtime PRs, including #98 | Does the combined tree validate and advertise the new version? |

## Validation boundaries

Each PR records its local and CI checks. Deterministic tests and component
validation do not prove that a model actually invokes a tool, preserves evidence,
or produces the required artifact. Live Claude acceptance remains unrun because
model access is unavailable; the batch supplies reviewable scenarios instead.

All agents and surviving skills are retained. Output styles remain deferred.
Licensing remains a maintainer decision; an attribution inventory is not a license.
Runtime PRs explicitly defer their manifest bumps to the coordinated release PR,
which must be reviewed and merged after the selected behavior changes.
