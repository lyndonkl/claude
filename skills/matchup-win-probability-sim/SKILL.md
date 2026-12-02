---
name: matchup-win-probability-sim
description: Computes P(we win at least K of N categories) for a head-to-head categorical matchup via Monte-Carlo simulation or Poisson-binomial approximation. Domain-neutral — works for any fantasy sport with H2H Categories scoring (MLB, NBA, NHL) or any zero-sum per-category competition. Use when you need matchup_win_probability, per_cat_win_probability, expected_cats_won, or variance_estimate; or when user mentions "matchup win probability", "head to head simulation", "Monte Carlo matchup", "Poisson binomial matchup", "P win 6 of 10", "category matchup simulation", or "weekly win probability".
---
# Matchup Win Probability Simulator

## Table of Contents
- [Example](#example)
- [Input contract](#input-contract)
- [Workflow](#workflow)
- [Common Patterns](#common-patterns)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

## Example

**Synthetic model check**, not a live league recommendation: ten categories, strict category wins, threshold 6. These are final-period projections under independent normal distributions; the low-count normal assumptions are illustrative, not validated baseball forecasts. ERA and WHIP are inverse.

| Cat | Our mean | Our stddev | Opp mean | Opp stddev | Inverse? |
|-----|----------|-----------|----------|-----------|----------|
| R | 42 | 8 | 38 | 7 | no |
| HR | 12 | 3.5 | 14 | 4 | no |
| RBI | 40 | 9 | 41 | 8 | no |
| SB | 6 | 2.5 | 4 | 2 | no |
| OBP | 0.335 | 0.015 | 0.328 | 0.014 | no |
| K | 55 | 10 | 50 | 9 | no |
| ERA | 3.85 | 0.45 | 4.10 | 0.50 | **yes** |
| WHIP | 1.22 | 0.08 | 1.28 | 0.09 | **yes** |
| QS | 4 | 1.5 | 3 | 1.4 | no |
| SV | 2 | 1.2 | 5 | 1.5 | no |

Using the unrounded normal probabilities gives:

- `per_cat_win_probability`: R .646649, HR .353351, RBI .466908, SB .733914, OBP .633508, K .644922, ERA .644922, WHIP .690854, QS .687002, SV .059175.
- Poisson-binomial: `matchup_win_probability = .526091`, `expected_cats_won = 5.561206`, `variance_estimate = 2.075626`.
- A reproducible 10,000-draw example using Python `random.Random(42).gauss`, drawing our side then opponent for each category in the displayed order: probability `.5172`, mean `5.5455`, sample variance `2.088139`. This sampling difference is within two estimated standard errors (about `.0050` each); it does not establish a different correlation model.

This is a close matchup under the stated assumptions. Pass the probability and uncertainty to the downstream variance policy; do not infer an automatic strategy from the word “favorite.” See the [template](resources/template.md#worked-example-yahoo-mlb-10-cat) for the full input and reproducible draw order.

## Input contract

Required:
- Nonempty unique `cat_list`, `cat_inverse_list` subset, and both `our_per_cat_projection` / `opp_per_cat_projection` covering every category without a resolved outcome override; no unknown extra keys.
- Each projection has finite `mean` and nonnegative finite `stddev` in the category's natural units. Zero means deterministic; missing uncertainty is not zero and must not be replaced with a tiny floor.
- `cat_win_threshold` and `tie_rule` from the caller's scoring contract. `tie_rule` is `strict` (ties score zero) or `half` (ties score 0.5); no universal league default. The supported matchup event is **category score >= threshold**. Require a positive threshold no greater than the category count, integer for strict scoring or half-integer for half scoring. If the actual win/tie/tiebreak rule cannot be represented by that event, return blocked rather than mislabel it a win probability.
- Final-period projections: counts include observed totals plus remaining production; ratio projections combine actual numerators/denominators with projected remaining production. Remaining-only comparisons can discard an existing lead. Include the as-of time, period, units, sources and assumptions.

Options: `sim_mode` (`monte_carlo` default or `poisson_binomial`), `n_simulations` (positive integer, at least 1000; default 10000), integer `random_seed`, `return_sim_trace` (default false), per-category `distribution_family` (`normal` default or `poisson`), and `cat_correlation_matrix` (null by default).

For Poisson counts, each side additionally supplies `offset` (observed nonnegative integer count, default 0). `mean` remains the **final mean**; sample `offset + Poisson(mean - offset)`. Require nonnegative remaining mean and `stddev² = mean - offset` within a stated numeric tolerance. Do not ignore conflicting dispersion inputs. A different count distribution needs an explicitly supported model, not silent substitution.

Optional `category_outcome_overrides`: a map from category to `win`, `tie`, or `loss`, with source/rule evidence, for already resolved outcomes such as a confirmed minimum-volume forfeit. These categories need no projection values: skip their draws and use the resolved score directly (null draws in traces). Do not encode forfeits as fictitious ERA/OBP values. Uncertain eligibility needs a joint scoring/volume model; if unavailable, block the affected overall probability.

See [resources/template.md](resources/template.md#input-schema). Missing inputs or unsupported semantics return a blocked result naming the gap; do not fabricate numeric outputs. Use a real computation tool. If unavailable or execution fails, report that limitation; do not claim simulations ran.

## Workflow

```
Matchup Win Probability Simulation Progress:
- [ ] Step 1: Validate projections, units and scoring contract
- [ ] Step 2: Select a compatible mode and distributions
- [ ] Step 3: Apply inverse comparison and resolved outcome rules
- [ ] Step 4: Execute seeded simulation or deterministic recurrence
- [ ] Step 5: Separate win probability, tie probability and category points
- [ ] Step 6: Return outputs, assumptions and audit trace
```

### Step 1: Validate inputs

Check the input contract before calculating. Validate dates, matching period/units, observed totals, supported ratio uncertainty, category keys and finite parameters. A qualitative quality score is not a projection mean or dispersion estimate. Preserve valid deterministic rows; reject negative or unknown standard deviations.

### Step 2: Choose mode

- **Monte Carlo** supports independent normal or Poisson categories, half-point ties, and the normal correlation model defined in [methodology](resources/methodology.md#correlated-categories).
- **Poisson-binomial (PB)** supports independent **binary strict wins** only. Reject `tie_rule=half` and any supplied correlation matrix; never substitute expected half-points for Bernoulli probabilities. Per-category strict-win probabilities may come from normal or Poisson models, with correct tie mass.
- A correlation matrix with any non-normal category is unsupported by this joint-normal method. Request a compatible joint model or report blocked; do not silently ignore it.

### Step 3: Apply comparison rules

Keep both sides' draws in natural units. Compute `margin = our_draw - opp_draw`, negating for inverse categories. Positive is a strict win, zero a tie. Use documented resolved outcome overrides directly without drawing that category. No extra rounding of draws unless supplied scoring rules explicitly require it; such rounding must also be modeled when deriving PB probabilities.

### Step 4: Execute

For MC, seed a local RNG and draw both sides independently from the selected per-category distribution, or use the documented joint normal covariance model. Zero standard deviation returns the mean exactly. For each category and simulation record:

```
strict_win = 1 if margin > 0 else 0
is_tie = 1 if margin == 0 else 0
category_points = strict_win + (0.5 * is_tie if tie_rule == "half" else 0)
score = sum(category_points)
matchup_won = (score >= cat_win_threshold)
```

For PB, obtain each **strict-win** probability from its distribution. Independent normals use `Phi(oriented_mean_margin / hypot(our_sd, opp_sd))`; if both SDs are zero, compare the means exactly. Independent Poisson differences use a discrete tail, including offsets; see [methodology](resources/methodology.md#non-normal-distributions). Resolved overrides supply their exact probabilities without projections. Apply the recurrence to the unrounded probabilities:

```
P_0(0) = 1
P_i(k) = P_{i-1}(k) * (1-p_i) + P_{i-1}(k-1) * p_i
P(matchup win) = sum(P_N(k) for k >= threshold)
```

### Step 5: Compute outputs

- `matchup_win_probability`: mean of the matchup indicator (MC), or PB tail.
- `per_cat_win_probability`: probability of a **strict win**, never expected points.
- `per_cat_tie_probability`: exact-tie probability, from the same model/run.
- `per_cat_expected_points`: strict-win probability plus half the tie probability only for half scoring.
- `expected_cats_won`: retained legacy field for **expected category points**; equals the sum of `per_cat_expected_points`. Under strict scoring it is the expected win count.
- `variance_estimate`: sample variance of category-point totals (MC, divide by S−1), or `sum(p_i*(1-p_i))` for independent strict wins (PB).

Only binary-compatible consumers may treat strict-win probabilities as the entire scoring distribution. Pass the tie probabilities and scoring metadata unchanged; the binary allocation method must block fractional scoring rather than reinterpret it.

### Step 6: Emit and check

Return the output contract, including `meta` with scoring event, tie rule, mode, inputs' period/as-of, seed, RNG/library version and draw order, distribution/offsets, outcome overrides, correlation assumptions, and estimated MC standard error (null for PB). Include the first 100 actual simulations only when requested; PB has no simulation trace.

Check probabilities are in [0,1], win+tie <= 1 per category, and expected points reconcile. Validate with the [rubric](resources/evaluators/rubric_matchup_win_probability_sim.json); a good average score never overrides missing inputs or unsupported scoring.

## Common Patterns

- **MLB ten-category illustration**: R, HR, RBI, SB, OBP, K, ERA, WHIP, QS, SV; ERA/WHIP inverse. Use the supplied threshold, ties and minimum-volume penalties. OBP uses its actual scoring denominator, ERA/WHIP innings recorded as outs before conversion.
- **NBA nine-category illustration**: PTS, REB, AST, STL, BLK, 3PM, FG%, FT%, TO; TO inverse. Rate projections require attempts; correlations require a sourced compatible model.
- **NHL illustration**: G, A, +/−, PIM, PPP, SOG, W, GAA, SV%, SO; confirm scoring direction. GAA uses time played, SV% shots faced.
- **Mid-week**: retain observed counts as fixed offsets and project only remaining uncertainty. A final ratio's uncertainty can approach zero as remaining play disappears; do not apply a remaining-sample SD directly to the final ratio.

## Guardrails

1. **Sampling precision is reported, not promised.** Estimated MC SE is `sqrt(p_hat*(1-p_hat)/S)`; at p=.5, 10,000 draws give .005 and 100,000 give .00158. Neither guarantees three-decimal accuracy. Boundary samples with no observed wins/losses do not prove certainty; use an appropriate interval or state the limitation.
2. **Distribution support matters.** Normals can generate impossible negative counts or ratios. Disclose the approximation or use a supported model; clipping/rounding changes the distribution and must be propagated to both modes.
3. **Ratio uncertainty needs evidence.** Require source/calibration and relevant volume. Generic per-observation constants are not verified facts. Missing denominators or uncertain minimum-volume penalties block the affected result.
4. **Correlation needs a joint model.** A finite symmetric PSD correlation matrix with unit diagonal describes within-team, natural-unit normal draws in category order. The model assumes the same matrix for both teams and independence between teams. Use a PSD-capable factorization for singular covariance; do not add arbitrary jitter to deterministic rows. Other dependence requires another explicit model.
5. **No universal correlation correction.** Correlation can change the tail and score variance; neither the sign nor size of a matchup-probability shift is fixed. PB cannot capture dependence from marginal probabilities alone.
6. **Variance labels matter.** `variance_estimate` concerns category points, not estimator uncertainty. Independent binary variance is at most N/4; with dependence, the population bound is N²/4. Finite sample variance is not required to equal either bound.
7. **One period, one opponent.** Season/playoff aggregation requires a separate conditional opponent-path model. Do not multiply unconditional weekly marginals and call it championship probability.

## Quick Reference

| Need | Method |
|---|---|
| Half-point category ties or actual simulation trace | MC with supplied scoring event |
| Independent binary outcomes, deterministic answer | PB |
| Correlated normal categories | MC with documented PSD-capable joint model |
| Independent low-count categories | MC or strict PB with shifted Poisson model |
| Repeated optimizer calls | Compatible PB; validate final assumptions before use |

Resources: [input/output template and example](resources/template.md), [mathematical methods](resources/methodology.md), [evaluator](resources/evaluators/rubric_matchup_win_probability_sim.json).

Upstream callers include `mlb-category-state-analyzer` and equivalent category analyzers. Downstream consumers include category allocation, lineup and variance policy. Preserve their configured rules and required evidence rather than supplying invented private framework files.
