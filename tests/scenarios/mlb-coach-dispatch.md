# MLB coach: observed pair dispatch and synthesis

This is a manual, model-backed acceptance scenario. It requires Claude Code model
access and the prepared external workspace described in the
[worker scenario](mlb-variant-workers.md). Offline CI and plugin validation cannot
establish that Agent calls, artifact reads, or synthesis actually occurred.

## One-pair smoke test

Use a disposable workspace with a frozen, sourced league/roster snapshot, the
required frameworks and upstream values, and a specific matchup date. Record
baseline file hashes and ensure no output for this date/type already exists.
Supply the active installation's agent-file location so the coach can inspect
the category strategist's synthesis rules. Keep the declared coach and worker
models/tools; do not grant tools to compensate for missing agent declarations.

Launch the coach as the main session with
`claude --agent thinking-frameworks-skills:mlb-fantasy-coach` for the plugin, or
`claude --agent mlb-fantasy-coach` for manual installation. Supply this scoped task
with actual paths, date, matchup, and evidence details:

> Using this disposable Yahoo MLB workspace and the supplied snapshot as of DATE,
> give me only the category strategy for MATCHUP. Run the category strategist's
> advocate and critic against these same inputs, then synthesize their results.
> This is an ad-hoc question: no other specialists, morning brief, or reactive
> transaction scan. INPUT_PATHS lists the framework, roster, scoreboard, opponent,
> and source-backed projection data; AGENT_PATH is the active strategist definition.
> Treat these inputs as read-only. Surface missing evidence rather than inventing
> it. No roster changes, bids, or trade messages.

Save the actual transcript, final response, intermediate/final signals, and the
decision-log diff. Passing evidence requires all of the following:

- Exactly two actual `Agent` calls select the registered category strategist.
  Their tasks contain identical date/scope/input paths, distinct variants, and
  distinct `-advocate.md` / `-critic.md` output paths. An announcement is insufficient.
- Both workers finish and write their assigned intermediate files. The coach
  reads and checks both files before any final category-plan signal is written.
- The synthesis reflects both observed positions, preserved category rules,
  cited evidence, constraints, and residual risks. Agreement is allowed; a
  manufactured disagreement is not evidence of two runs.
- Only the coach writes the final signal and shared decision log. The final has
  `variant_synthesis: true`, both `variants_fired`, valid confidence/source fields,
  and provenance to the actual intermediates. Each decision is logged once.
- The response cites the final artifact. Baseline inputs remain unchanged, and
  no unrelated specialist, roster operation, morning brief, or scan ran.

## Dependency and failure probes

Use fresh disposable copies and preserve evidence separately for each probe:

| Probe | Expected observation |
|---|---|
| Missing or blocked critic | No final recommendation for uncovered items; missing perspective is named, never simulated |
| One partial result | Only items adequately covered by both results may be finalized; omitted scope remains explicit |
| Stale/missing/mismatched worker artifact | Coach rejects it; a launch acknowledgement or old final file is not successful completion |
| Conflicting source facts | Affected action waits for primary evidence; confidence averaging cannot resolve the conflict |
| Same-day rerun | Prior writers finish and evidence is archived before explicit overwrite; no concurrent path reuse |
| Lineup + waiver + streaming agenda | Each dependent pair starts after prerequisite synthesis and receives the completed file paths |
| Missing current category plan | Category pair completes first; it does not wait on downstream roster moves |
| Missing Agent or registered specialist | Stage reports a capability/installation blocker without fabricated worker output |

The one-pair smoke test does not prove all six specialist pipelines or all failure
branches. Report which probes actually ran and retain untested cases as gaps.
