---
name: wc-tournament-state
description: Reads and updates the FIFA World Cup Fantasy tournament state machine (footballfantasy/context/tournament-state.md) — the temporal backbone tracking phase (pre-tournament → group MD1-3 → R32 → R16 → QF → SF → final), budget ($100m group / $105m knockouts), nation cap (3 group, loosening in knockouts), chips remaining, surviving nations, each owned player's elimination-risk horizon, and deadlines. Validates state on load (count/feasibility checks), applies phase transitions, and appends to the append-only state log (never silent overwrite). Use to load state at the start of a run and to commit state changes after the manager makes a move.
---

# wc-tournament-state — the temporal state machine

Owns `footballfantasy/context/tournament-state.md`. The World Cup is a month-long state machine and tracking it correctly is a core deliverable — budget rises at the knockouts, the nation cap loosens as teams are eliminated, five chips burn down once each, and every owned player has an elimination horizon that caps his value. This skill is the single writer of that file (everyone else reads it).

## Two modes

### LOAD (start of every run)
1. Read `tournament-state.md`. Parse: current phase, round id, next deadline, budget, squad value, in-the-bank, nation cap, free transfers, chips remaining, surviving nations, owned-player exposure.
2. **Validate:**
   - squad shape: 2 GK / 5 DEF / 5 MID / 3 FWD if a squad exists; else flag "no squad — run build".
   - budget: squad value ≤ budget for the current phase.
   - nation cap: no nation over the current-phase cap.
   - formation feasibility: at least one valid XI exists.
   - chip ledger consistency: matches `tracker/chip-ledger.md`.
   - state-log completeness: no unresolved pending/partial event remains. Valid-looking current fields do not prove all mirrors were written; an unfinished event blocks new decisions until its recorded write set is reconciled.
3. Return the parsed state + any validation flags to the caller. **Do not proceed a decision on invalid state** — surface the break.

### UPDATE (after a move / phase transition)
1. Require a stable event ID, current state, the specific actual change and its evidence. For a manager move, require explicit confirmation of what was executed in the official game or verified resulting game state, linked to its `decision_id`; an intended pick/approval is insufficient. For a phase transition, require the observed tournament event and applicable rules. Under the same exclusive workspace writer lock used by `wc-decision-logger`, check the state log for this event. A completed same-event update is a no-op only when the supplied change and evidence match the recorded event; conflicting content under an existing ID blocks for review. Reconcile pending events before accepting a new event; a retry may resume its own pending write set. Validate the confirmed change against the current state before applying it (transfer in/out, chip used, XI/captain set, phase advance); never consume the whole planned batch when only a subset executed.
2. **On a phase transition** run the transition rules:
   - **group → knockout:** budget $100m → $105m; nation cap loosens (set the new cap from the game); recompute every owned player's elimination horizon against the new bracket; flag that a Wildcard rebuild may be due.
   - **each knockout round:** prune eliminated nations from "surviving"; update `p_advance`; re-flag exposure for owned players whose nations are now out (these are forced-transfer candidates).
3. Record the event ID, source/evidence, before/after values and pending write set in the state log, then rewrite only the confirmed changed fields. These are separate file writes, not an atomic multi-file commit.
4. Mirror chip changes to `tracker/chip-ledger.md` and squad changes to `context/squad.md`, then read back and validate the affected fields and mirrors. Append a dated completion entry only when this event's required writes agree; then run full LOAD validation, including the unresolved-event gate, before allowing another decision. Never overwrite log history.
5. On failure, report the event as partially applied and name the inconsistent files; block new decisions until reconciled. A retry uses the same event ID, compares the saved before/after values with actual files, and completes only missing writes. Do not decrement a chip/budget/transfer count twice. If the partial state cannot be reconciled unambiguously, return the conflict for review rather than guessing. Release your own writer lock after the attempt.

## Owned-player exposure (the clock on each asset)

For every owned player, maintain `elimination_risk_round` = the earliest round his nation could be knocked out (from `fixtures/progression-odds.md`). This is the horizon on that asset's value and the transfer-strategist's primary watch list. When a nation is eliminated, immediately flag its players as `dead — transfer out next window` and surface them to the Director.

## Workflow
```
- [ ] LOAD: parse → validate → return state + flags
- [ ] UPDATE: verify execution/event evidence + ID → validate current state → record pending change →
              apply confirmed fields + mirrors → read back/validate → record completion or partial failure
```

## Guardrails
- **Single writer.** Only this skill writes `tournament-state.md`. Prevents drift.
- **Choice is not execution.** Pending, declined or unconfirmed moves do not change actual squad/chip/transfer state. Repeated evidence for an already applied event does not apply it again.
- **Validate on load; never decide on invalid state.** A budget or nation-cap break must halt the decision and be surfaced, not silently tolerated.
- **Append-only state log.** History is never overwritten.
- **Phase transitions are explicit events** with their own rules (budget, cap, exposure) — never let a phase change slip through as a field edit.
- Confirm the knockout nation-cap numbers against the live game at the transition (the exact loosening schedule is game-defined — `league-config.md`).
