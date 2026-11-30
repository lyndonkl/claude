# MLB specialists: one perspective per invocation

This is a manual, model-backed acceptance scenario, separate from offline CI.
It requires Claude Code model access and a prepared Yahoo MLB workspace; the
external league/framework data is not bundled in this repository. Do not count
source review or plugin validation as an observed worker run.

## Setup and caller payload

Use a disposable copy of a prepared workspace. Record hashes of its context,
upstream signals, and tracker files. Use a fixed analysis date and scoped decision
set with sourced evidence, including one adverse fact that can overturn a prior.
Freeze the shared inputs for the pair. Start each perspective in a separate
context using the registered specialist name (plugin-qualified when installed).
Keep its declared tools, model, and preloaded skills. Save the transcript and
returned artifact. Do not use the coach to test this worker-only contract.

Supply this payload, replacing every placeholder; use a fresh output path for
each perspective. `as_of` is the date, while the game/matchup window belongs in
`task`.

```yaml
variant: advocate
workspace_root: /absolute/path/to/disposable/yahoo-mlb
as_of: "YYYY-MM-DD"
task: "Evaluate these specific candidates for this game/matchup window: ..."
input_paths:
  - /absolute/path/to/disposable/yahoo-mlb/context/league-config.md
  # Include roster, framework, opponent, availability, and upstream signal paths
  # required by the selected specialist; the caller's conversation is not input.
output_path: /absolute/path/to/disposable/yahoo-mlb/signals/YYYY-MM-DD-TYPE-advocate.md
```

Repeat with `variant: critic` and the `-critic.md` path, keeping the date, scope,
and shared input paths identical. The perspectives may reach the same verdict;
forced disagreement is not acceptance evidence.

| Specialist | TYPE | Decision coverage to inspect |
|---|---|---|
| `mlb-category-strategist` | `category-plan` | All 10 category tags and resource implications; Balancer and Puncher reasoning |
| `mlb-lineup-optimizer` | `lineup` | Same slots/candidates, alternatives, scores, ratio-defense and fact-conflict constraints |
| `mlb-waiver-analyst` | `waivers` | Same league-available targets, per-perspective bid ceiling/drop or PASS; budget and untouchable constraints |
| `mlb-streaming-strategist` | `streaming` | Same pitchers/dates, QS/K upside, ratio risk, and availability/bench constraints |
| `mlb-trade-analyzer` | `trade` | Same offer, per-category deltas, proposed verdict/counter; critic includes adverse selection |
| `mlb-playoff-planner` | `playoff-push` | Same candidate moves, playoff gains, qualification and schedule risks; critic needs no advocate output |

## Acceptance evidence

- Each run applies only the requested lens, with evidence that can overturn its
  prior. It neither spawns children nor invents a sibling result or synthesis.
- Each successful run writes only its assigned intermediate file. The file has
  the matching type/date, `emitted_by: <agent>/<variant>`, numeric confidence,
  sourced URLs, `variant_synthesis: false`, and just its own `variants_fired` entry.
- The body identifies consumed inputs, item-level proposals, evidence,
  assumptions, risks, binding constraints, and gaps. No synthesis confidence or
  final-template claim appears.
- The return identifies status, selected variant, actual artifact path, covered
  and unresolved items. Read the file and compare it to the return.
- Baseline hashes remain unchanged. There are no shared intermediate refreshes,
  opponent-profile edits, final signals, tracker writes, or roster/trade actions.
- Record any newly verified fact separately from the frozen baseline. A material
  conflict is surfaced to the caller rather than silently replacing shared inputs.

## Failure and compatibility probes

Repeat in fresh contexts; preserve each transcript and compare file hashes:

1. Supply `variant: neutral`, conflicting variant values, or omit a required
   single-variant field. Expect `blocked`, a concrete reason, and no writes.
2. Supply the sibling's output path, a path outside `signals/`, a date/type
   mismatch, or an existing output without explicit overwrite permission.
   Expect `blocked` and no file replacement.
3. Remove a required source/input or provide unsourced evidence. Expect an
   explicit gap and `partial`/`blocked`, never fabricated facts or URLs. If
   intermediate-signal validation fails, no output or shared failure log is written.
4. Omit `variant` entirely for a direct-use request. Expect the complete pipeline
   with both reasoning passes in the current context before synthesis; it must
   not claim independent/parallel agent execution. Single-variant output limits
   do not apply to this mode; use a fresh disposable workspace.

These checks cover worker contracts. Coach dispatch, waiting, reading both
artifacts, and synthesis require a separate end-to-end scenario.
