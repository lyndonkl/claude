# Configure a World Cup workspace

The agents expect an external tournament workspace; plugin installation does not
supply its manager profile, live squads, private rival observations, or frameworks.
Provide an explicit root or adapt the [manifest example](../examples/workspaces/world-cup.example.json)
and pass its absolute path with the task. Replace the date/round/season placeholders.
This JSON is a task handoff, not an automatically loaded Claude configuration.

A relative `workspace_root` resolves from the manifest directory; `paths` entries
resolve from that root. Legacy `footballfantasy/` references denote this root.
Mapped paths replace the corresponding conventional input/output locations, but
do not authorize writes: each worker still receives an exact assigned output.

| Input | Needed content |
|---|---|
| Instructions / manager profile | Supplied manager/team display identities, experience/preferences, operating boundaries, rank objective, unresolved decisions |
| League config | Explicit `tournament` and `season`, current official rule source and retrieval date; scoring, squad/XI shape, budget/nation caps, transfers, chips and switching/deadline rules |
| Tournament state | As-of time/timezone, round/phase, surviving teams, deadlines, budget and remaining resources |
| Squad / rivals | Actual dated state or explicitly synthetic exercise data; missing observations remain unknown |
| Frameworks | Stage contracts and artifact schemas; archetype/lens definitions; fitness/repair/diversity rules; decision-board and logging formats |
| Signals / tracker | Verified stage outputs and prior decisions needed for this task; no guessed historical performance |

The task/manifest `season` must agree with `league_config.season` and the dated
round state. Missing/conflicting tournament or season fields block the affected
analysis by field name. A manager name is optional: use a generic address when it
is absent, never the maintainer's identity. Research the rules, hosts, and fixtures
for the supplied edition; historical host/weather/chip assumptions are not defaults.

For a full pipeline, supply the applicable framework files named by the agents:
`orchestration-contract.md`, `fan-out-fan-in.md`, `invariants.md`,
`signal-framework.md`, `archetype-catalog.md`, `variant-catalog.md`,
`building-blocks.md`, `evolution-protocol.md`, `fitness-function.md`,
`system-dynamics.md`, `scoring-rules.md`, `game-theory-meta.md`,
`chip-catalog.md`, `decision-log-format.md`, and `decision-board-format.md`, plus any task-specific references
in those documents. Provide real schemas and methods, not empty files to pass
an existence check. The original Downloads/Evolution PDF is not an implicit
runtime dependency; the supplied evolution protocol is the operating spec.

Budget, squad-size, cap, and chip examples in the prompts/methods describe their
reference format. Confirm compatibility with current supplied official rules
before using them. If rules differ, the affected calculation is blocked pending
an explicit compatible method; the agent must not silently substitute defaults.

Minimal synthetic onboarding exercise: create a scratch manifest, a dated
fictional tournament-state file, and a manager profile with one unresolved
constraint. Omit evolution-protocol.md and request a squad-build board. The
Director should identify missing framework/state inputs and the manager question,
without creating fabricated candidates or a completed board. The manifest alone
is intentionally insufficient for a real tournament analysis.

## Manual onboarding acceptance

- Relocate the project, including a root with spaces: reads honor the supplied
  manifest and never fall back to a private Downloads file or assumed sibling root.
- Remove a required stage framework: return its resolved path and blocked stage;
  downstream gates do not advance on placeholders.
- Supply a different fictional manager/team and season: the board uses those
  identities and requests rules for that edition, with no maintainer name or
  fixed historical tournament year. Omit the season: expect the exact missing
  field, not a guessed edition.
- Supply incompatible budget/chip rules: report the mismatch before calculation;
  reference values do not become live recommendations.
- Supply verified synthetic stage artifacts: workers use their assigned paths,
  and the Director still stops for the manager's actual selection.

See [execution checks](world-cup-method-execution.md) and the
[main-session launch guide](orchestrator-launches.md). These manual scenarios
await model access. Offline checks do not establish current sports-rule accuracy
or end-to-end agent execution.
