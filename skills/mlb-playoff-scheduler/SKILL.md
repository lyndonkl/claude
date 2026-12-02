---
name: mlb-playoff-scheduler
description: Counts MLB games per team during the supplied fantasy playoff windows and grades opponent quality. Emits playoff_games, playoff_matchup_quality, and holding_value for trade and lineup decisions. Use for playoff schedules, game counts, holding value, and deadline planning. Before the configured playoff_planning_start, returns an explicit null-valued stub; missing calendar fields block the task rather than supplying historical dates.
---

## Runtime inputs

Before using this method, read the [shared MLB runtime input contract](../mlb-league-state-reader/resources/runtime-inputs.md). Use the caller's resolved workspace, current league/team identity, rules, and dated source inputs; the examples below are not live defaults. Missing or incompatible inputs block the affected step.

# MLB Playoff Scheduler

## Table of Contents
- [Example](#example)
- [Workflow](#workflow)
- [Signal Outputs](#signal-outputs)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

## Example

Synthetic arithmetic illustration in a historical setting; these are not verified player/schedule facts. Replace identities, dates, rules, metrics, and baselines with sourced inputs.

**Scenario**: It is 2026-07-14. The trade deadline (Aug 6) is three weeks away. User asks "should I hold Junior Caminero (TB, 3B) or trade him for a pitcher?" The trade-analyzer needs `playoff_games`, `playoff_matchup_quality`, and `holding_value` for Caminero before it can weigh the offer.

**Research pass (web search every fact, cite every URL)**:
- MLB.com schedule -> TB plays 20 games across playoff weeks 21-23 (7 / 7 / 6).
- Week 21 (Aug 17-23): TB @ BAL (3), TB vs TOR (4). Opp wOBA avg (weighted by games): 0.322
- Week 22 (Aug 24-30): TB @ NYY (3), TB vs BOS (4). Opp wOBA avg: 0.338
- Week 23 (Aug 31-Sep 6): TB vs CLE (3), TB @ DET (3). Opp wOBA avg: 0.308
- Game-weighted opposing staff wOBA allowed: (7 x 0.322 + 7 x 0.338 + 6 x 0.308) / 20 = 0.3234. For this example only, the compatible league staff baseline is 0.320.

**Normalization pass**:
- `playoff_games` = 7 + 7 + 6 = **20** (strong volume; max observed in the league this year is 21)
- `playoff_matchup_quality` (hitter view) = 50 + (0.3234 - 0.320) x 500 = **51.7** (opposing staffs allow slightly more offensive production than the baseline -> slightly softer for the hitter)
- `holding_value` = 0.6 x (20 / 21 x 100) + 0.4 x 51.7 = **77.82** (round only for display)

**Downstream composition**:
- `mlb-trade-analyzer` reads the dated inputs and heuristic scores. The hitter's 77.82 supports a within-role schedule comparison; it cannot by itself justify a hitter-for-pitcher trade verdict because games and projected pitching appearances use different opportunity units.
- `mlb-playoff-planner` reads the same signals to identify roster holes for playoff weeks (e.g., missing or low scheduled opportunity requires a role-specific review, not an automatic bench decision).

**Pre-July 1 behavior**:
If the skill is invoked before 2026-07-01, it emits a minimal signal file with all three fields set to `null`, `confidence: 0.0`, and body text: "Insufficient signal -- too early. Schedule volatility (trades, rotation flux, injuries) before July makes playoff projections unreliable. Re-run after July 1."

## Workflow

Copy this checklist and track progress:

```
MLB Playoff Scheduler Progress:
- [ ] Step 1: Check date gate (as_of >= configured playoff_planning_start)
- [ ] Step 2: Read the ordered configured playoff week windows
- [ ] Step 3: For each MLB team, pull the schedule for the configured windows
- [ ] Step 4: Count games per team per week
- [ ] Step 5: Source opponent wOBA and compatible league baselines
- [ ] Step 6: Compute playoff_matchup_quality per team (volume-weighted)
- [ ] Step 7: Compute holding_value per team (blend volume + quality)
- [ ] Step 8: Map per-team scores to every rostered player
- [ ] Step 9: Emit signal file and validate
```

**Step 1: Check the date gate**

Use the supplied `as_of` and timezone. Validate `playoff_planning_start` and the ordered `playoff_weeks` entries first; missing or invalid fields return `needs_input` with no computed signal. If `as_of` is earlier than the activation date, skip Steps 2–8 and emit the null-valued stub with that date as the next eligible run. See [resources/methodology.md](resources/methodology.md#pre-gate-stub).

**Step 2: Define playoff week windows**

Read every `{week, start, end}` from the supplied league config; do not reconstruct dates from the original weeks 21–23. Require valid, nonoverlapping ordered intervals in the configured season/timezone. Build one grid column per configured week. Use the union of those dates for schedule lookup, excluding gaps between windows. Record `window_calendar_days` for the volume normalization; game counts may exceed calendar days because doubleheaders count twice.

**Step 3: Pull each MLB team's schedule**

Web-search mlb.com/schedule and FanGraphs team schedule pages. See [resources/methodology.md](resources/methodology.md#schedule-lookup) for queries and fallbacks. Cite every URL.

- [ ] MLB.com /schedule: filter by team, each configured playoff date range
- [ ] Cross-check against FanGraphs team page (catches recent reschedules / doubleheaders)
- [ ] Note confirmed doubleheaders (count as 2 games on the same calendar day)
- [ ] Flag any postponement risk (team in a rain-heavy city with makeup games pending)

**Step 4: Count games per team per week**

For each of the 30 MLB teams, tally games in each configured playoff week. Output a 30-row grid. See [resources/template.md](resources/template.md#per-team-games-grid) for the output format.

- [ ] Integer games for every configured playoff week
- [ ] Total = sum across those windows (the per-team `playoff_games` figure)

**Step 5: Score each opponent**

For each opponent, pull two metrics:
- **For hitter-side scoring**: opposing team's staff wOBA allowed (season-to-date as of the run date). Lower = tougher matchup.
- **For pitcher-side scoring**: opposing team's lineup wOBA vs RHP and vs LHP (handedness-aware). Lower = easier matchup for a pitcher.

Also source the matching league aggregate baseline: staff wOBA allowed for hitters, lineup wOBA vs the same throwing hand for pitchers. Use the same provider, season, cutoff, and metric/split definition; record them with the values. No historical constant or alternate metric substitutes for a missing baseline. See [resources/methodology.md](resources/methodology.md#opponent-quality-scoring).

**Step 6: Compute `playoff_matchup_quality`**

Volume-weighted across all games in the configured playoff windows:

```
For hitters on team T:
  avg_opp_wOBA_allowed = sum over games g of (opp_staff_wOBA_allowed_g) / playoff_games_T
  playoff_matchup_quality = clamp(50 + (avg_opp_wOBA_allowed - league_staff_wOBA_allowed) x 500, 0, 100)

For pitchers on team T:
  avg_opp_lineup_wOBA = sum over games g of (opp_lineup_wOBA_vs_P_handedness_g) / playoff_games_T
  playoff_matchup_quality = clamp(50 + (league_lineup_wOBA_vs_hand - avg_opp_lineup_wOBA) x 500, 0, 100)
```

Anchor: 50 means the sourced matching league baseline; higher means softer opposition. The slope 500 is a transparent ranking heuristic (0.010 wOBA = 5 points), not a calibrated probability or demonstrated predictive model. Require complete compatible game-weighted inputs and a positive game count; otherwise retain verified counts but set quality and holding_value to null with a needs_input reason. Never fill a missing value with 0 or 50 or average only known opponents. See [resources/methodology.md](resources/methodology.md#normalization-rules).

**Step 7: Compute `holding_value`**

Blend volume and quality:

```
volume_score = min(100, (playoff_games / window_calendar_days) x 100)
holding_value = 0.6 x volume_score + 0.4 x playoff_matchup_quality
               (clamped [0, 100])
```

Rationale: more games carry more weight than softer opponents (volume is certain; opponent wOBA will wobble). See [resources/methodology.md](resources/methodology.md#holding-value-weights) for the weight justification and alternative blends (e.g., punting specific categories changes the weights).

**Step 8: Map team scores to players**

Hitters inherit their team's games and quality. Pitchers use the hand-specific quality view and role-specific projected opportunity volume, then recompute holding_value. Retain opportunity units and compare only compatible roles/windows; these scores do not normalize hitting games against pitching starts/appearances. Null quality blocks the dependent holding_value and ranking. See [resources/methodology.md](resources/methodology.md#pitcher-handedness-adjustment).

**Step 9: Emit and validate**

Prepare the payload using [resources/template.md](resources/template.md). Before any write, resolve the supplied framework's exact `playoff-push` type and filename: the historical `signals/YYYY-MM-DD-playoff.md` convention requires an explicit mapping. Validate every active or deferred payload via `mlb-signal-emitter`; missing naming/type/provenance or nullable-field support returns the payload inline with `needs_schema`, not an invented alias or direct write. Score the output against [resources/evaluators/rubric_mlb_playoff_scheduler.json](resources/evaluators/rubric_mlb_playoff_scheduler.json). Minimum standard: average 3.5+.

## Signal Outputs

| Signal | Range | Meaning |
|---|---|---|
| `playoff_games` | nonnegative integer | Games scheduled across the configured windows; retain doubleheaders even when the count exceeds calendar days. |
| `playoff_matchup_quality` | 0-100 or null | Volume-weighted opponent strength. 50 = neutral. >50 = softer opponents (good to hold). Hitter view uses opposing staff wOBA allowed; pitcher view uses opposing lineup wOBA vs this pitcher's hand. |
| `holding_value` | 0-100 or null | 0.6 x volume + 0.4 x quality. Heuristic schedule ranking within compatible roles/windows; missing required inputs leave it null. Thresholds support review, not an independent trade verdict. |

Downstream: `mlb-trade-analyzer` uses `holding_value` to value both sides of any proposed deal. `mlb-playoff-planner` uses `playoff_games` to flag bench vs start decisions for playoff weeks.

## Guardrails

1. **Before the supplied activation date, return the stub.** Missing activation/calendar inputs block the task instead. Never substitute July 1 or invent a completed schedule.

2. **Quality 50 means the matching league baseline.** Do not re-center the scheduled-opponent sample to its median. Volume and holding_value are separate heuristics; they do not inherit a 50-at-league-average guarantee.

3. **Require provenance before scoring.** Trace game counts, opponent metrics, and matching baselines to dated sources. Unverified required data leaves quality/holding_value null; a confidence discount is not a substitute. Persist partial/null payloads only when the supplied schema supports them; otherwise return inline needs_schema.

4. **Doubleheaders count as 2.** If MLB.com schedule lists two games on the same calendar day, that is 2 games for that team. Some scraped sources collapse them -- cross-check.

5. **Use handedness-specific opponent wOBA for pitchers.** A LHP facing the Yankees (heavy LHB lineup) is not the same as a RHP facing the Yankees. Use opposing lineup wOBA vs LHP for LHP pitchers, vs RHP for RHP.

6. **Season-to-date wOBA, not projection.** The opponent quality score uses actual season stats as of the run date. Do not project forward -- projections add noise without adding signal for the supplied playoff window.

7. **Keep observed game counts.** Count each scheduled game within the supplied windows, including doubleheaders; do not impose a 21-game cap.

8. **Holding value is not trade value.** `holding_value` answers "is this player more valuable for MY playoff run than the replacement-level player available?" It is not a generic trade-market price. The trade-analyzer combines `holding_value` with market value to reach the final verdict.

9. **Refresh when requested after activation.** Schedule changes may stale a prior signal. Use the caller's cadence; this method creates no recurring job.

## Quick Reference

**Playoff windows**: use the supplied ordered `playoff_weeks`; `window_calendar_days` is the size of their date union, excluding gaps.

**Key formulas**:

```
playoff_games = sum(games in each configured playoff window)

For hitters:
  playoff_matchup_quality = clamp(50 + (avg_opp_staff_wOBA_allowed - league_staff_wOBA_allowed) x 500, 0, 100)

For pitchers:
  playoff_matchup_quality = clamp(50 + (league_lineup_wOBA_vs_hand - avg_opp_lineup_wOBA_vs_hand) x 500, 0, 100)

volume_score = min(100, (playoff_games / window_calendar_days) x 100)

holding_value = 0.6 x volume_score + 0.4 x playoff_matchup_quality
               (clamped [0, 100])

Before configured activation: playoff_games = null, playoff_matchup_quality = null,
            holding_value = null, confidence = 0.0,
            body = "insufficient signal -- too early"
```

**Key sources** (see `yahoo-mlb/context/frameworks/data-sources.md`):

- MLB schedule: https://www.mlb.com/schedule
- FanGraphs team schedule: https://www.fangraphs.com/teams/{team}/schedule
- Team staff wOBA allowed: https://www.fangraphs.com/leaders.aspx (pitching leaders, team totals)
- Team lineup wOBA vs RHP/LHP: https://www.fangraphs.com/leaders.aspx (batting, splits -> team totals)
- Park factors (for cross-check): https://www.fangraphs.com/guts.aspx?type=pf&season={configured_season}

**Inputs required**: as_of/timezone, playoff_planning_start, ordered playoff_weeks, current schedule sources, complete opponent wOBA and matching dated league baselines; optionally a roster to scope output (otherwise all MLB teams).

**Outputs produced**: one signal file at `signals/YYYY-MM-DD-playoff.md` with YAML frontmatter, a 30-row per-team games grid, per-team opponent-quality table, and per-player mapping for rostered players. Before activation, emits a clearly marked stub that downstream consumers must not treat as a computed schedule.

**Key resources**:

- **[resources/template.md](resources/template.md)**: Signal file template, per-team games grid, per-player mapping table
- **[resources/methodology.md](resources/methodology.md)**: Schedule lookup procedure, opponent quality scoring, normalization formulas, pre-gate stub behavior, handedness adjustments
- **[resources/evaluators/rubric_mlb_playoff_scheduler.json](resources/evaluators/rubric_mlb_playoff_scheduler.json)**: 8-criterion quality rubric
