---
name: wc-player-ev
description: Computes one player's expected FIFA World Cup Fantasy points for a single round (xEV) from a scout signal — folding start probability, the 60-minute appearance cliff, fixture-and-minutes-scaled npxG/xA, clean-sheet and defensive-action floors, the penalty/set-piece premium, and the card/concede downside into one number plus its full decomposition, variance, ceiling, and floor. This is the atomic EV unit the whole system samples from. Use whenever a single player's per-round point distribution is needed — called by wc-scout, every wc-strategist genotype, wc-matchday-tactician, and wc-fitness-eval (which sums these into raw_xEV). Reads the scout signal; never re-scouts. Emits a player-ev signal.
---

# wc-player-ev — the atomic expected-points unit

Implements the `xEV(player)` formula defined in `footballfantasy/context/frameworks/scoring-rules.md`. Everything in this system that talks about a player's value — a strategist weighting a pick, the captain ladder sampling a candidate's distribution, `wc-fitness-eval` summing `raw_xEV` — ultimately samples the number this skill produces. So it has one job and must do it precisely: turn a **scout signal** (minutes model, npxG/xA, set-piece duty, card/rotation/injury risk) plus the round's **fixture** and **clean-sheet** signals into a player's expected points for *this* round, with the decomposition exposed so downstream agents reason about *why*, not just *how much*.

Two properties dominate every other term and must never be smoothed over:
1. **The 60-minute cliff.** The appearance tier is a step function, not linear in minutes — 59' and 60' are one point apart, and nearly every defensive/clean-sheet return requires the 60' threshold. A nailed-on starter banks this floor; a rotation risk's whole distribution shifts down and widens. Minutes security is the single biggest EV driver after goals.
2. **The penalty / set-piece premium.** A confirmed penalty taker and primary set-piece deliverer carries a structurally higher xG/xA than open-play numbers alone imply. This premium is large, position-agnostic, and must be surfaced explicitly (it is a top-3 focus on the FIFA strategy ladder and the reason a mid-price pen-taker often out-EVs a pricier non-taker).

This skill is the **floor-and-ceiling factory**. It does not decide captaincy (that sequencing belongs to `wc-captain-ladder`, which samples the per-player distribution this skill emits), does not score rank-relative fitness (that belongs to `wc-fitness-eval`), and does not derive its own clean-sheet probability or fixture difficulty (those are upstream signals — read them, never recompute).

## When to invoke

- `wc-scout` chains into it to attach an EV to a player it has just profiled.
- Any `wc-strategist` genotype calls it per candidate player and then *re-weights* the output by genotype (A2 multiplies appeal by low-ownership leverage; A5 maximises the floor term; A4 leans on the fixture-scaled attacking terms against a weak opponent). The skill returns a neutral xEV; the archetype tilt happens in the caller.
- `wc-matchday-tactician` calls it for XI/bench ordering and to feed the captain ladder the distributions it sequences.
- `wc-fitness-eval` consumes the emitted `player-ev` signals as `raw_xEV` inputs — it must **read** them, not re-derive.

## Input and output handoff

Accept either the scout's explicit personnel intermediate or a completed scout signal, keyed by the same player and round. The initial producer is `wc-scout` in `stage=evaluate`: it applies this method after the fixture and team clean-sheet artifacts pass validation. A completed scout signal is **not** required to calculate the first player EV. Require the exact personnel/scout, fixture and clean-sheet paths and this player's assigned `output_path`; return missing prerequisites to the caller. `fixture_mult` must be a positive finite, separately calibrated multiplier, never the ordinal `fd_att`/`fd_def` band. Later consumers reuse the validated player-EV artifact; any authorized recomputation uses a distinct assigned path and records the changed inputs.

## Workflow

```
- [ ] 1. Read the supplied personnel intermediate or scout signal for this player+round (start_prob, p60, npxg90, xa90, setpiece_share, pen_taker, rotation_risk, injury, suspension, minutes_model). DO NOT re-scout.
- [ ] 2. Read the round fixture signal (opponent strength / mismatch) and the clean-sheet signal (p_cs, expected_ga for the player's team). DO NOT recompute them.
- [ ] 3. Confirm the supplied scoring table, eligibility thresholds and bracket rules. If unconfirmed but explicitly supplied, label every result provisional; neither absolute values nor relative ordering are guaranteed. Missing/contradictory rules block the affected calculation.
- [ ] 4. Resolve the minutes projection: expected_minutes from minutes_model; derive minutes_factor (= proj_min / 90) and the two appearance probabilities (P(plays), P(plays60+)).
- [ ] 5. Scale attacking output: xG_adj = npxg90 × minutes_factor × fixture_mult; xA_adj = xa90 × minutes_factor × fixture_mult. Add the penalty/set-piece premium into xG_adj/xA_adj where the scout confirms the duty.
- [ ] 6. Compute each EV term with the position-specific lambdas (goal weights GK10/DEF6/MID5/FWD4; cs weights GK4/DEF4/MID1/FWD0; etc.).
- [ ] 7. Sum to xEV. Build the decomposition (one line per term, signed).
- [ ] 8. Estimate variance, ceiling (P90-ish best realistic line), floor (P10-ish — usually the no-60'/blank line).
- [ ] 9. Set confidence: cap at 0.35 if minutes are unconfirmed or any load-bearing fact is web-unconfirmed; cap provisional if step 3 failed.
- [ ] 10. Emit the `player-ev` signal via wc-signal-emitter. Return its path.
```

## The method

### Formula and sign convention (validate against the supplied scoring rules)

```
xEV(player) =   p_play · appearance_below_threshold
              + p60 · (appearance_at_threshold − appearance_below_threshold)
              + λ_goal(pos) · xG_adj
              + λ_assist · xA_adj
              + λ_cs(pos) · p_cs_eligible_player
              + E[save_points] + E[def_action_points]
              + E[set_piece_residual_points]
              + E[card_points] + E[concede_points]  # signed nonpositive terms, added once
```

All point values and scoring functions are read from `scoring-rules.md`. `minutes_bonus` is the difference between the total qualifying tier and the lower appearance tier, never the full qualifying tier again. Card/concede expectations are signed points; do not subtract an already negative value. The skill never hard-codes them in a way that survives a rules update — if that file says `confirmed: false`, every absolute number below is provisional.

### Position weight table (from scoring-rules.md — the part that makes positions differ)

| λ | GK | DEF | MID | FWD | note |
|---|---|---|---|---|---|
| `appearance_below_threshold` (1–59') | +1 | +1 | +1 | +1 | floor of any pick that gets on the pitch |
| `appearance_at_threshold` (60+ total) | +2 | +2 | +2 | +2 | incremental bonus is 2−1=1, not 2 |
| `λ_goal` | **10** | **6** | **5** | **4** | a DEF goal pays more but fires far less often |
| `λ_assist` | 3 | 3 | 3 | 3 | position-flat |
| `λ_cs` (clean sheet, 60+) | 4 | 4 | 1 | 0 | the defensive-stack engine; MID gets a token, FWD nothing |
| save scoring (per 3 saves) | +floor(saves/3) | — | — | — | average the scoring function over the save distribution |
| `λ_defact` (def-actions threshold) | — | +2 | +2 | — | CB/full-back clearances-blocks-interceptions or tackles; the hidden floor |
| concede scoring (per 2 conceded) | −floor(goals/2) | −floor(goals/2) | — | — | signed bracket expectation; not −expected_GA/2 |
| `λ_card` | −1 yellow / −3 red | same | same | same | position-flat |

The asymmetry the manager already knows but the math must honour: **a defender's goal is worth 6 to a forward's 4, but a centre-back's per-match npxG is a fraction of a striker's**, so on raw goal EV forwards still win — *except* a set-piece-threat CB against a weak, set-piece-vulnerable opponent, whose `xG_adj` can spike enough that `6 × xG_adj` rivals a forward's `4 × xG_adj`. That crossover is exactly what this skill exists to surface; do not pre-judge it, compute it.

### Term-by-term

**1. Minutes resolution (do this first — it gates everything).**
From the scout's `minutes_model` derive an `expected_minutes` projection. Then:
- `minutes_factor = expected_minutes / 90` (a 70-minute projection ⇒ ~0.78; this scales all open-play output linearly — a player on the pitch 78% of the match generates ~78% of a 90-minute xG/xA baseline).
- `P(plays) = p_play` from the numerical minutes model. If derived from start/cameo probabilities, cameo is an unconditional, disjoint substitute-appearance probability; do not add a conditional chance directly to `start_prob`.
- `P(plays 60+) = p60` is **unconditional**, with `0 ≤ p60 ≤ p_play ≤ 1`. If the input instead gives `P(60+ | plays)`, multiply by `p_play` once and label the conversion. Use the actual rule threshold if it differs from 60.
- Require numerical expected minutes and probabilities (or a supplied minutes distribution from which to compute them); qualitative labels such as “90-floor” alone do not determine a number. Separate any defensive-action eligibility rule from appearance/CS thresholds; do not impose 60 minutes where the supplied rule does not.

The cliff in practice: a nailed starter with `p60 ≈ 0.92` banks the bonus tier almost every week; a 65%-to-start rotation risk with `p60 ≈ 0.5` loses roughly half the appearance bonus *and* half the clean-sheet EV *and* widens variance — model it as the probability-weighted step, never as "minutes × a rate."

**2. Fixture & minutes scaling of attacking output.**
```
fixture_mult = opponent-adjusted multiplier from wc-fixture-progression's `fixture` signal
               (a striker vs a leaky minnow > 1; vs an elite, deep-block defence < 1)
xG_adj = npxg90 · minutes_factor · fixture_mult
xA_adj = xa90   · minutes_factor · fixture_mult
```
`npxg90`/`xa90` are **non-penalty** per-90 rates from the scout (npxG strips penalties so they aren't double-counted). `fixture_mult` is read, not derived — `wc-fixture-progression` already encodes opponent defensive/attacking strength for this specific fixture, and the team's clean-sheet probability comes from `wc-clean-sheet-model`. Typical band: ~0.6 (brutal matchup) to ~1.5 (mismatch); the fixture signal supplies the exact value.

**3. The penalty / set-piece premium (fold in here, then avoid double-count).**
If the scout flags `pen_taker: true`, add the expected penalty contribution into `xG_adj`:
```
xG_adj += P(team wins a penalty this match) · P(this player takes it) · P(scores | takes)
```
A primary penalty taker on a side that draws ~0.25–0.4 penalties/match is carrying meaningful extra goal expectation that open-play npxG misses entirely — this is the premium, and it is why pen-takers are a top-3 scout focus. For primary set-piece *delivery* (corners, direct free-kicks), add the incremental created-chance expectation into `xA_adj`. Whatever portion of set-piece value you have **already** folded into `xG_adj`/`xA_adj` here must NOT be re-added by the standalone `λ_setpiece · set_piece_share` term — that residual term covers only set-piece duty value not already expressed as xG/xA (e.g. a "won penalty" the player draws but doesn't take). Keep the books clean: premium counted once.

**4. Clean-sheet term (position-specific).**

Use `λ_cs(pos) × p_cs_eligible_player`, where the probability is the **joint event** that the player meets the supplied minutes threshold and satisfies the clean-sheet rule over their scoring exposure. Read team `p_cs` from the upstream clean-sheet signal; it is a full-match team probability, not already conditioned on player minutes. A documented full-match proxy with independent eligibility uses `p_cs_eligible_player = p60 × p_cs`, with bounds `0 ≤ p_cs_eligible_player ≤ p60`; do not divide by an invented `typical_starter_p60` or multiply p60 twice. If exit-time rules matter, use a supplied compatible joint model or mark the term unassessed; a goal conceded after a qualifying substitution does not automatically erase an earned clean sheet under such rules.

**5. Saves (GK only).**

Compute `E[save_points] = Σ_s P(s saves during scoring exposure) × save_points(s)` using the supplied scoring function (for example `floor(s/3)`). Shots on target include goals and are not all saves. Do not substitute shots-on-target or divide their mean by 3 as an exact bracket expectation. A sourced save distribution/exposure model is required; absent it, return this term unassessed rather than inventing it.

**6. Defensive-actions threshold (DEF / ball-winning MID — the hidden floor).**
```
+ λ_defact · P(player hits the CBI/tackles threshold this match)
```
From the scout's per-90 defensive-action rate and the fixture (a defender vs a side that attacks a lot sees more clearance/interception volume → higher threshold-hit probability). This is the term that gives a busy attacking full-back or a destroyer-mid a potential source of points when a clean sheet fails, without assuming statistical independence, and it is why such players are not pure clean-sheet lottery tickets.

**7. Signed card and conceding terms.**

Apply the supplied card scoring to the joint yellow/red outcomes, including any second-yellow treatment; do not double-charge or independently add mutually exclusive card outcomes. `E[card_points] ≤ 0` is added once.

Read the upstream signed conceding expectation/distribution. For a full-match player under the stated rule `penalty(g) = −floor(g/2)`, use `E[concede_points] = Σ_g P(G=g) × penalty(g) ≤ 0`, added once. This is not `−expected_GA/2`: floor scoring is nonlinear. The team distribution must match the player's scoring exposure; if a shorter exposure requires adjustment, use a supplied documented model or return the term unassessed. Never treat missing points as zero.

### Worked micro-example (synthetic supplied rules; not a current scoring assertion)

Assume a defender plays 90 minutes with probability 1 (`p_play=p60=1`), lower appearance tier 1 and qualifying total 2, goal weight 6, clean-sheet weight 4, `npxg90=.12`, fixture multiplier 1.4, and supplied assist EV .2. Goals conceded are Poisson with mean .7, so full-match `p_cs=exp(−.7)=.496585`. The supplied defensive-action threshold probability is .60 with reward 2; expected signed card points are −.15. No penalty/set-piece residual is added beyond the rates.

```
appearance = 1*1 + 1*(2−1)                  = 2.000000
scoring xG = .12*1*1.4                      = .168000
goal = 6*.168                              = 1.008000
assist                                     = .200000
clean = 4*exp(−.7)                         = 1.986341
def_actions = 2*.60                         = 1.200000
concede = −E[floor(G/2)], G~Poisson(.7)     = −.161649
card                                       = −.150000
xEV                                        = 6.082692
```

For this Poisson example, `E[floor(G/2)] = λ/2 − (1−exp(−2λ))/4`; this identity verifies the bracket expectation, not a replacement for a different supplied scoring/exposure model. These marginal means alone do not establish variance or percentiles; report those unassessed until a joint outcome distribution is supplied.

### Variance, ceiling, floor

Numerical variance/P10/P90 require an explicit joint outcome model and executed computation; means and plausible best/worst stories are insufficient. Record distribution/dependence assumptions and distinguish a heuristic scenario bound from a percentile. Missing required terms or a missing distribution produce an explicitly partial result with null/unassessed fields only when the supplied schema permits; otherwise return blocked. Downstream fitness/captain ranking must not consume missing values as zero.

- **variance** — from the spread of the discrete outcome lattice: appearance tier (binary cliff), goals (0/1/2 at xG_adj), assists, the clean-sheet binary, cards. A pen-taker and a set-piece CB are *high-variance-up* (fat right tail); a no-attacking-return holding mid on a coin-flip-minutes leash is *high-variance-down*. Report a single variance number plus a `variance_band: low|medium|high`.
- **ceiling** — the realistic top line (≈P90): the player starts, plays 90, returns (goal/assist), and the team keeps a clean sheet where applicable. This is what the captain ladder cares about.
- **floor** — the realistic bottom line (≈P10): usually the *no-60'* or *blank-and-booked* outcome. For a rotation risk the floor is near zero or negative (a 20-minute cameo with a yellow). The floor is the term `wc-fitness-eval` leans on when `θ=protect`.

The ceiling/floor split is the whole reason this skill emits a distribution and not a point estimate: A5 (EV Maximizer) reads the floor, A2 (Differential Hunter) reads the ceiling, the captain ladder reads both.

## Output (the `player-ev` signal)

Emit via `wc-signal-emitter` to the exact player output path assigned by the caller:

```yaml
---
type: player-ev
round: <round id, e.g. 2026-grp-md2>
date: <YYYY-MM-DD>
emitted_by: wc-player-ev
confidence: <0.00–1.00>          # ≤0.35 if minutes unconfirmed or a load-bearing fact web-unconfirmed
source_urls:
  - <scout signal path or url>   # facts trace to the scout signal / fixture / clean-sheet signals, or manager-provided
provisional_scoring: <true|false>   # true if scoring-rules.md is not confirmed:true → absolute magnitudes caveated
---
player: <name>
team: <nation>
position: <GK|DEF|MID|FWD>
price: <m>
fixture: <opponent + home/away>
minutes:
  expected_minutes: <n>
  minutes_factor: <proj_min/90>
  start_prob: <0–1>            # from scout — not re-derived
  p_play: <0–1>                # unconditional appearance probability
  p60: <0–p_play>              # unconditional qualifying-minutes probability
xEV: <number>                  # the headline
decomposition:                 # signed, sums to xEV — MANDATORY (the board/fitness explain through it)
  appearance: <n>
  minutes_60_bonus: <n>
  goal:      <n>   # λ_goal(pos) · xG_adj
  assist:    <n>   # λ_assist · xA_adj
  clean_sheet: <n> # λ_cs(pos) · joint eligible-player CS probability
  saves:     <n>   # GK only
  def_actions: <n> # DEF/ball-winning MID
  set_piece_residual: <n>   # premium NOT already folded into goal/assist
  card:      <nonpositive n> # signed expectation, added once
  concede:   <nonpositive n> # signed bracket expectation, added once; GK/DEF only
scaled_inputs:
  xG_adj: <n>      # npxg90 · minutes_factor · fixture_mult (+ pen premium if taker)
  xA_adj: <n>
  fixture_mult: <n>
  pen_taker: <true|false>
  pen_premium_in_xG: <n>      # portion of xG_adj from penalties (0 if not taker)
variance: <n>
variance_band: low|medium|high
ceiling: <n>       # ~P90 realistic best line
floor: <n>         # ~P10 — usually the no-60'/blank line
flags:
  - <e.g. "penalty taker — top-3 EV premium">
  - <e.g. "rotation risk: p60 0.5, re-check XI ~24h pre-lock">
  - <e.g. "yellow-card accumulation: one booking from a knockout suspension">
recheck_before_lock: <true|false>   # true whenever minutes are projected, not confirmed
---
```

## Guardrails

- **Read the scout signal; never re-scout.** `start_prob`, `p60`, `npxg90`, `xa90`, `setpiece_share`, `pen_taker`, `rotation_risk`, `injury`, `suspension` all come from the `scout` signal. The initial evaluation may read the assigned personnel intermediate instead of a completed scout signal. If neither provides the required fields for this player+round, return that personnel scouting must run first — do not fabricate minutes or rates.
- **Never recompute an upstream signal.** `P(clean sheet)`, `expected_GA`, and `fixture_mult` are read from `wc-clean-sheet-model` and `wc-fixture-progression`. Re-deriving them here would desync the system and double-handle uncertainty.
- **Confirm `scoring-rules.md` is `confirmed: true` before trusting absolute magnitudes.** If it is not, set `provisional_scoring: true` and caveat the xEV — *both relative ordering and absolute magnitudes may change when rules are confirmed.*
- **Cap confidence at 0.35 when minutes are unconfirmed** (predicted XI not yet out, or `injury`/`suspension` unresolved) or any other load-bearing fact could not be web-confirmed, and set `recheck_before_lock: true`. Minutes are the dominant lever — an unconfirmed start makes the whole distribution speculative.
- **Honour the 60' cliff as a step, not a ramp.** Do not approximate the appearance bonus as `minutes/90 × bonus`. It is gated on `p60`. Apply each clean-sheet/defensive eligibility rule separately as supplied; do not infer all use the appearance threshold.
- **Count the set-piece/penalty premium exactly once.** Whatever you fold into `xG_adj`/`xA_adj` must not also appear in the `set_piece_residual` term. Report `pen_premium_in_xG` so the caller can see it.
- **xEV is neutral; archetype tilt belongs to the caller.** Do not bake ownership leverage, rank objective, or genotype weighting into xEV — that is `wc-fitness-eval`'s and the strategists' job. This skill emits the raw per-round distribution they sample.
- **Decomposition is mandatory and must sum to xEV.** The board and the fitness function explain options through it; a bare number is not a valid output.
- **Captaincy is out of scope.** Emit the per-player distribution; `wc-captain-ladder` handles the across-kickoff doubling. Do not 2× anything here.
