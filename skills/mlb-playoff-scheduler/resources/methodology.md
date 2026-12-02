# MLB Playoff Scheduler Methodology

Detailed procedures for counting games in the configured fantasy playoff windows, scoring opponent quality, and computing `playoff_games`, `playoff_matchup_quality`, and `holding_value`. All facts must come from web search with URL citations.

## Table of Contents
- [Pre-Gate Stub](#pre-gate-stub)
- [Week Window Definition](#week-window-definition)
- [Schedule Lookup](#schedule-lookup)
- [Opponent Quality Scoring](#opponent-quality-scoring)
- [Normalization Rules](#normalization-rules)
- [Holding Value Weights](#holding-value-weights)
- [Pitcher Handedness Adjustment](#pitcher-handedness-adjustment)
- [Doubleheaders and Makeup Games](#doubleheaders-and-makeup-games)
- [Degraded-Data Behavior](#degraded-data-behavior)

---

## Pre-Gate Stub

Require the supplied `as_of`, timezone, `playoff_planning_start`, and ordered `playoff_weeks` (`week`, `start`, `end`). Missing/invalid fields return `needs_input` before writes; do not infer dates from a previous season. Before activation, emit the [stub](template.md#pre-gate-stub-template) with null signals, `confidence: 0.0`, the actual gate, and the next eligible run date. Do not compute or claim completed schedule research. A stub is not a usable numeric signal.

After activation, run when requested; this method does not schedule itself. Any weekly cadence belongs to the caller.

## Week Window Definition

Read the configured week IDs and intervals directly. Validate ordered, nonoverlapping start/end dates and season/timezone compatibility. Build the date union, preserving gaps and short/extended scoring periods. Set `window_calendar_days` to the size of that union. Count every scheduled game in it, including both games of a doubleheader; do not impose a 21-game maximum. Record the actual windows in the output so consumers can reject incompatible dates.

---

## Schedule Lookup

**Primary source**: MLB.com schedule.
- URL pattern: `https://www.mlb.com/schedule/YYYY-MM-DD` (shows all games that day, all teams)
- Or team-scoped: `https://www.mlb.com/{team-slug}/schedule/YYYY` (full season)

**Secondary cross-check**: FanGraphs team schedule.
- URL pattern: `https://www.fangraphs.com/teams/{team}/schedule`
- FanGraphs is usually fresher on makeup games and rescheduled doubleheaders.

**Procedure**:

1. For each date in the configured window union, fetch the MLB.com daily schedule page. Record every scheduled game with: date, away team, home team, start time, status.
2. For each MLB team, tally games that fall in each configured week.
3. Cross-check against the team-scoped FanGraphs page for any team whose total diverges from the available dates and known doubleheaders.
4. Capture the URL for every page consulted into `source_urls:`.

**Search queries (when URL patterns don't resolve)**:
- `MLB schedule {window_date} all games`
- `{MLB team} schedule {configured season} {window month}`
- `{MLB team} makeup games {configured season}`

**Fallback**: If mlb.com is unreachable, use ESPN (`espn.com/mlb/schedule`) or CBS Sports (`cbssports.com/mlb/schedule`). Flag lower confidence (0.6 instead of 0.9) and add a red-team finding.

---

## Opponent Quality Scoring

The opponent-quality input differs for hitters vs pitchers:

### For hitters

**Metric**: Opposing team's staff-level **wOBA allowed**, season-to-date as of the run date.

**Why**: For a rostered hitter, the relevant question is "how good are the pitchers he'll face?" The aggregated staff wOBA-allowed is a clean summary -- it bakes in the rotation + bullpen + home-park effect.

**Source**:
- FanGraphs team pitching leaderboard: `https://www.fangraphs.com/leaders.aspx?pos=all&stats=pit&lg=all&team=0&type=8`
- Filter: configured season, team totals, metric = actual wOBA allowed (not xwOBA).
- Alternative: Baseball Savant team pitching page.

**Rule**: Use staff-level, not the expected starter's individual wOBA-allowed. The staff figure is more stable and captures the bullpen innings a hitter accumulates against.

### For pitchers

**Metric**: Opposing team's **lineup wOBA** split by handedness.

**Why**: A LHP facing a LHB-heavy lineup (e.g., Yankees vs LHP) has a very different matchup than facing a RHB-heavy lineup. Use the lineup's wOBA against the specific hand of the pitcher.

**Source**:
- FanGraphs team batting splits: `https://www.fangraphs.com/leaders.aspx?pos=all&stats=bat&lg=all&team=0&type=8` -> Splits tab -> vs LHP / vs RHP.
- Alternative: Baseball-Reference team splits page.

### Comparable baselines and metric direction

[FanGraphs' wOBA definition](https://library.fangraphs.com/offense/woba/) describes offensive production, with higher values better for the batting side and league averages varying by season. Consequently, higher **opposing staff wOBA allowed** is softer for our hitter; higher **opposing lineup wOBA** is tougher for our pitcher. This direction is an interpretation of the metric, not evidence validating this skill's score scale.

Source the league aggregate staff wOBA allowed and league aggregate lineup wOBA vs each required throwing hand from the same provider, season-to-date cutoff, and metric/split definition as the opponent figures. Record value, source, season, cutoff, and split. Use a published aggregate or a reproducible aggregation with the statistic's correct denominator; do not call an unweighted mean of team values the league aggregate. Do not replace actual wOBA with xwOBA, ERA, OPS, or wRC+ in this formula. An alternate metric would require a separately defined, comparable method; this skill returns missing inputs instead.

---

## Normalization Rules

`playoff_games` is an opportunity count. Quality and holding_value are bounded scores, not probabilities; only quality has a 50-at-baseline anchor.

### `playoff_matchup_quality` (wOBA heuristic)

Require finite, nonnegative sourced metrics, compatible finite league baselines, positive game and window-calendar-day counts, and a value for every scheduled opponent game. Compute the game-weighted averages using all scheduled games (doubleheaders twice); never drop missing games from the denominator.

```
For hitters on team T:
  avg_opp_staff_wOBA = sum(opp_staff_wOBA_allowed for each game) / team_games
  quality = 50 + (avg_opp_staff_wOBA - league_staff_wOBA_allowed) x 500

For pitchers on team T with handedness H:
  avg_opp_lineup_wOBA = sum(opp_lineup_wOBA_vs_H for each game) / team_games
  quality = 50 + (league_lineup_wOBA_vs_H - avg_opp_lineup_wOBA) x 500

playoff_matchup_quality = clamp(quality, 0, 100)
```

Use this one formula throughout. Equality with the matching league baseline produces exactly 50. Higher opposing staff wOBA allowed raises hitter quality; higher opposing lineup wOBA lowers pitcher quality. Do not re-anchor against the median of the selected opponents. Retain precision until display rounding.

The slope 500 is a heuristic scale inherited by this method: a 0.010 wOBA difference means 5 score points before clamping. Neither the slope nor the holding-value weights/thresholds have established predictive calibration here. Source documentation establishes the metric's meaning, not this heuristic's performance. The game-weighted team schedule view is also a proxy for a pitcher's eventual opponent mix; disclose that limitation.

Synthetic boundary illustration (baseline 0.320 only for this illustration):

| Opponent metric | Hitter quality (staff allowed) | Pitcher quality (lineup) |
|---|---|---|
| 0.300 | 40 | 60 |
| 0.320 | 50 | 50 |
| 0.340 | 60 | 40 |

A missing baseline, incompatible split/cutoff, nonfinite value, zero scheduled games, or any missing opponent metric produces `playoff_matchup_quality: null` and `holding_value: null` with the exact reason. Keep verified game counts separately; zero games is observed zero opportunity, not neutral quality. Exclude unresolved rows from ranking and trade arithmetic. See [degraded-data behavior](#degraded-data-behavior).

### `playoff_games`

Integer count. No normalization -- it is the raw game count. Downstream consumers use the count with its supplied windows; there is no fixed 21-game maximum.

### `holding_value`

See [holding-value-weights](#holding-value-weights) below.

---

## Holding Value Weights

**Formula**:

```
volume_score = min(100, (playoff_games / window_calendar_days) x 100)  (0-100, scales linearly)
holding_value = 0.6 x volume_score + 0.4 x playoff_matchup_quality
                clamp to [0, 100]
```

**Weight justification**:

- **Volume weight 0.6**: Game count is certain (once the schedule is final) and directly scales accumulated stats. A player with 20 games produces ~18% more counting stats than a player with 17 games, regardless of opponent.
- **Quality weight 0.4**: Opponent quality matters but is noisier. A single hot/cold week from an opponent moves wOBA materially. Volume dominates because it's the primary lever the fantasy manager can exploit by roster construction.

**Alternative weight profiles** (if the user is punting specific categories):

| Scenario | Volume weight | Quality weight | Rationale |
|---|---|---|---|
| Default (balanced roster) | 0.60 | 0.40 | Described above |
| Punting ERA/WHIP | 0.80 | 0.20 | Only counting K, QS, SV -- volume even more dominant |
| Chasing OBP (hitters) | 0.40 | 0.60 | Quality of opposing pitching matters more for walk-heavy stats |
| Desperate category push | 0.30 | 0.70 | Short-term focus on soft matchups in a tight category |

The default 0.60/ 0.40 is what this skill emits. Alternative blends must be labeled separately. These are ranking heuristics, not validated forecasts. Preserve opportunity units: hitting games, projected starts, and relief opportunities are not interchangeable. Compare only compatible roles/windows; the shared calendar-day denominator does not establish cross-role comparability. Missing quality or volume leaves holding_value null.

**Clamp rationale**: The formula cannot exceed 100 or go below 0 under valid inputs, but floating-point arithmetic or an edge-case wOBA (e.g., 0.450 opposing lineup) can push the quality term out of bounds. Always clamp at the end.

---

## Pitcher Handedness Adjustment

**Step 1**: Determine the pitcher's throwing hand (RHP or LHP) from FanGraphs player page.

**Step 2**: For each opposing team the pitcher's team faces, use the opposing lineup's wOBA against that hand.

**Step 3**: Compute `playoff_matchup_quality` as in [normalization-rules](#normalization-rules), using the hand-specific opposing wOBA.

**Example**:
- Synthetic illustration, not a sourced player forecast: Blake Snell (LAD, LHP) faces [SF, COL, SD, CHC, SF, MIL] during playoff weeks.
- Opposing lineup wOBA vs LHP for each: [0.305, 0.340, 0.310, 0.315, 0.305, 0.320].
- Volume-weighted average (equal weights, one game each for this illustration): 0.3158.
- With an explicitly illustrative matching league LHP baseline 0.310, `playoff_matchup_quality` = 50 + (0.310 - (1.895 / 6)) x 500 = **47.08** (slightly tougher than that baseline). In a real run, source the baseline; 0.310 is not a default.

**Switch pitchers**: For a rare switch-handedness pitcher or one with extreme reverse splits, note it in `red_team_findings` and use the hand that matches their actual deployment.

**Starter vs reliever volume**:
- For starters, `playoff_games` is projected *starts* in the configured playoff windows. Typical: 4 starts (if on a 5-day cycle). Document turn order in the notes.
- For closers/high-leverage relievers, `playoff_games` approximates save/hold opportunities -- typically 0.6 x team game count for a primary closer.
- For middle relief, `playoff_games` = team game count x usage rate (0.3-0.5 typical).

---

## Doubleheaders and Makeup Games

**Doubleheader rule**: Two games on the same calendar day count as 2 games toward `playoff_games`. Many scraped schedule sources collapse doubleheaders into a single entry -- cross-check by comparing MLB.com to FanGraphs.

**Quality caveat**: A confirmed bullpen game can change the actual opponent mix. Record that uncertainty; this season-to-date staff heuristic does not automatically model it or justify an extra numeric bonus. Do not invent a changed wOBA for that game.

**Makeup game rule**: If a game is postponed earlier in the season and the makeup falls inside the playoff window, it counts. Check MLB.com for "makeup" tags on the daily schedule. Flag any still-TBD makeup dates as red-team findings.

**Rainout risk**: Tropicana Field, Marlins Park (retractable), Globe Life Field (retractable), and Rogers Centre are rain-proof. Outdoor parks in rain-heavy cities (Pittsburgh, Cleveland, Cincinnati, Washington, New York) carry postponement risk. This is informational only -- do not penalize `playoff_games` for potential rainouts; the makeup usually lands inside the window.

---

## Degraded-Data Behavior

If a schedule, opponent metric, or matching league baseline is missing/incompatible:

1. Return the exact missing fields and affected rows as `needs_input`, with source coverage and dates. Lower confidence in usable partial results and record the limitation.
2. Preserve verified counts; an unverified schedule count remains null, not zero. If any metric required for a row is unavailable, set its quality and dependent holding_value to null. Do not drop missing opponents, impute a neutral 50, or substitute ERA/OPS/xwOBA.
3. Exclude null rows from rankings, arithmetic, and trade recommendations that require them. Caller may use independent complete evidence with the limitation stated.
4. Persist partial/null fields only when the caller's supplied schema explicitly supports them; otherwise return the payload inline with `needs_schema`, without claiming a saved signal. Never invent provenance to satisfy validation.


---

## Output Summary

After running, the signal file at `signals/YYYY-MM-DD-playoff.md` contains:

1. YAML frontmatter with `type: playoff-push`, `source_urls`, `synthesis_confidence`, `red_team_findings`.
2. A per-team games grid (30 rows).
3. A per-team opponent-quality table with volume-weighted averages.
4. A per-player mapping table covering every player on the user's roster.
5. Grouping: strong holds / neutral / trade candidates.

The playoff-planner and trade-analyzer read this file; they do not re-derive the signals. Re-run weekly.
