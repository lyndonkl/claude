---
name: wc-decision-logger
description: Appends FIFA World Cup Fantasy decisions to tracker/decisions-log.md — logging not just what the manager chose but the full OPTION SET they chose from, which option the board recommended, whether the manager overrode it, and the manager's stated reasoning. Also archives the full generation (population → offspring → board → pick) to generations/, and updates the archetype scoreboard (which genotypes' blocks were chosen/won) and the manager's revealed preferences. Append-only; never overwrites. The override rows are the system's most valuable learning signal. Use after the manager picks an option off a board.
---

# wc-decision-logger — log the choice, the option set, and the why

Implements `footballfantasy/context/frameworks/decision-log-format.md`. The key difference from a normal decision log: here we record a **choice among presented options**, including the recommendation, the override, and the manager's reasoning — because three learning loops feed on exactly that (archetype scoreboard, revealed preferences, specialist calibration). A bare "chose B" teaches nothing.

## Inputs (from the Director, after the manager picks)
- The board (option set with lineage + fitness + variance + dissent), the recommended default.
- The manager's pick, any modification, their stated reasoning, the objective θ/k in force.
- For a retry or execution follow-up: the existing `decision_id`; for execution updates, the manager's actual-move confirmation or verified game-state evidence and its timestamp. A choice alone is not evidence of execution.

The Director applies this method as the sole recording owner. Serialize record/state writes with an exclusive workspace lock (for example, atomic `mkdir` of an assigned lock directory through `Bash`); if another writer holds it, return blocked rather than racing a read-then-append. Release only your own lock after the write attempt, never hold it across a manager wait, and do not silently remove an unexplained stale lock. Verify the supplied format can retain the fields below before writing.

## Workflow

```
- [ ] 1. Allocate a unique decision_id for a new choice, or reuse the supplied ID for a retry/follow-up
- [ ] 2. Record the full option set + pick + reasoning + override as chosen, execution pending
- [ ] 3. Archive that choice's full generation to generations/<round>/<decision_id>.md
- [ ] 4. Reconcile the chosen-block scoreboard and revealed-preference note once per decision_id
- [ ] 5. Read back each artifact; return decision_id, paths, record status and any unfinished steps
- [ ] 6. On later confirmation, append a dated execution update under the same ID; do not recount the choice
```

## Entry schema (per `decision-log-format.md`)
```markdown
### {iso8601} | {decision_type} | round {round_id}
- decision_id: {round_id}-{decision_type}-{NN}
- objective: θ={..}, k={..}
- board_options: [ A "{handle}" — lineage — fitness — variance ; B … ; C … ]
- recommended_default: {option}
- manager_pick: {A | modified A | own plan}
- manager_modification: {what they changed}
- manager_reasoning: {their stated why — verbatim/close; this is gold}
- override?: {yes/no}
- execution_status: {pending | partial | confirmed | not_executed}
- execution_evidence: {actual moves, source and timestamp; null until supplied}
- state_update_status: {not_applied | partial | reconciled}
- key_assumptions: {what the pick bets on}
- dissent_carried: {strongest case against the pick}
- confidence: {0–1}
- will_verify_on: {round id}
- outcome: {null at choice time; later dated outcome update references this decision_id}
- outcome_recorded_on: {null until that sourced outcome update}
- what_we_learned: {null until the later review note}
```
`decision_type` ∈ `squad-build | matchday | transfer | captain | chip | ad-hoc`.

Allocate `NN` from the complete existing decision log and archive names while holding the writer lock, not just the last few log entries. Save and return the ID with the choice before dependent writes. On retry, check the existing choice under that ID matches the supplied board/pick; conflicting content blocks rather than overwrites. A genuinely new or revised choice gets a new ID linked to the earlier decision. Preserve the historical pick; append dated execution/correction notes keyed to its ID instead of rewriting the original reasoning.

`round-review` is a caller-supplied workspace workflow, not a bundled worker. Pass it this same-ID update contract: observed outcomes and learning notes are dated additions, preserving the original choice and earlier evidence. If its supplied format instead requires destructive in-place replacement, reconcile the format with the manager before writing; do not silently treat the formats as compatible.

## Generation archive (the evolutionary trail)
Write `generations/<round>/<decision_id>.md` capturing the whole search: the population (each archetype's candidate + self-dissent), the fitness table with decompositions, the offspring with lineage + repair logs, the diversity report, the board, and the manager's pick. Create a new file without replacing an existing archive. A retry reuses it only after verifying the same decision's contents; a mismatch is a conflict. Repeated captain/transfer choices in one round therefore retain separate histories. This archive is the immutable choice snapshot; later execution evidence belongs to the decision's dated log updates.

## Scoreboard + revealed-preference updates
- **Archetype scoreboard:** record each decision's chosen-block contributions under its `decision_id`, then derive totals from unique contributions. Do not blindly increment on every invocation. Chosen counts measure preference even if the action is not executed; realized points/wins require confirmed execution and the actual observed outcome. Missing execution is not a zero-point performance result.
- **Revealed preferences:** on override/modification, append a one-line note tagged with `decision_id` to `manager-profile.md` describing the stated tilt. Reuse an existing same-ID note on retry; do not append it twice. These describe the choice, not proof of an in-game move.
- **Interrupted writes:** the log, archive, scoreboard and profile are separate writes, not one atomic transaction. Report which artifacts were verified. On retry, read them by ID and reconcile only missing steps. An existing log entry must not cause an unfinished archive or scoreboard update to be skipped; ambiguous legacy totals without source IDs require reconciliation before claiming completion.

## Guardrails
- **Preserve history.** Never overwrite a prior choice or archive. Later execution/outcome corrections are dated and linked to the same decision ID, preserving the original evidence.
- **Log the option set and the reasoning, always** — not just the pick. The override rows are the highest-value training signal; capture the manager's words.
- **One entry per decision**; one generation archive per decision. Keep `decision_id`s unique and chronological.
