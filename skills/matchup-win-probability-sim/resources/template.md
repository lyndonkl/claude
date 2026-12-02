# Matchup Win Probability Simulator — Templates

Input schema, output schema, and a worked example (MLB Yahoo 5x5 / 10-cat) running both sim modes on the same inputs for direct comparison.

## Table of Contents
- [Input Schema](#input-schema)
- [Output Schema](#output-schema)
- [Worked Example: Yahoo MLB 10-Cat](#worked-example-yahoo-mlb-10-cat)
- [Per-Cat Projection Worksheet](#per-cat-projection-worksheet)
- [Sim Trace Audit Format](#sim-trace-audit-format)
- [Mode Comparison Template](#mode-comparison-template)

---

## Input Schema

```json
{
  "our_per_cat_projection": {
    "<cat_name>": {"mean": <float>, "stddev": <float>},
    ...
  },
  "opp_per_cat_projection": {
    "<cat_name>": {"mean": <float>, "stddev": <float>},
    ...
  },
  "cat_list": ["<cat_name>", "..."],
  "cat_win_threshold": <integer or half-integer score>,
  "cat_inverse_list": ["<cat_name>", "..."],
  "projection_context": {"period": <string>, "as_of": <timestamp>, "units": <object>, "sources": <list>, "dispersion_model": <object>},
  "n_simulations": <int, default 10000>,
  "random_seed": <int | null>,
  "sim_mode": "monte_carlo" | "poisson_binomial",
  "tie_rule": "half" | "strict",
  "cat_correlation_matrix": <float[N][N] | null>,
  "distribution_family": {"<cat>": "normal" | "poisson", "..."},
  "category_outcome_overrides": {"<cat>": "win" | "tie" | "loss"},
  "return_sim_trace": <bool, default false>
}
```

**Required fields**: `our_per_cat_projection`, `opp_per_cat_projection`, `cat_list`, `cat_win_threshold`, `cat_inverse_list`, `tie_rule`, and period/as-of/source/scoring metadata. For Poisson rows add the observed integer `offset`; `mean` is final total and `stddev² = mean-offset`. Outcome overrides require rule evidence.

**Defaults**:
- `n_simulations = 10000`
- `sim_mode = "monte_carlo"`
- No tie-rule default: use the supplied scoring contract.
- `cat_correlation_matrix = null` (independence)
- `distribution_family = "normal"` per cat
- `return_sim_trace = false`

**Validation rules**:

| Check | Rule |
|-------|------|
| Coverage | every unresolved cat exists in both projection dicts; resolved outcome overrides need rule evidence, not fictitious projections |
| Threshold range | `(0, N]`, integer for strict scoring, half-integer for half scoring; event must match the caller's actual rule |
| Inverse subset | `cat_inverse_list ⊆ cat_list` |
| Dispersion | finite `stddev >= 0`; preserve valid zero, block unknown; Poisson variance must equal remaining intensity |
| Sim count | if `sim_mode="monte_carlo"`, `n_simulations >= 1000` (warn below 10000) |
| Correlation matrix | finite, symmetric, PSD, unit diagonal, correct dimension; only the supported joint-normal MC model |
| PB constraint | strict category wins only; correlation matrix must be null; no half-points as Bernoulli probabilities |

---

## Output Schema

```json
{
  "matchup_win_probability": <float in [0, 1]>,
  "per_cat_win_probability": {"<cat_name>": <strict-win probability>, ...},
  "per_cat_tie_probability": {"<cat_name>": <tie probability>, ...},
  "per_cat_expected_points": {"<cat_name>": <expected category score>, ...},
  "expected_cats_won": <float>,          // legacy name: sum of expected category points
  "variance_estimate": <float>,
  "sim_trace": [                       // only if return_sim_trace=true
    {
      "sim_index": <int>,
      "our_draws":  {"<cat>": <float>, ...},
      "opp_draws":  {"<cat>": <float>, ...},
      "cat_wins":   {"<cat>": 0.0 | 0.5 | 1.0},
      "cats_won":   <float>,
      "matchup_won": <bool>
    },
    ... (first 100 sims only)
  ],
  "meta": {
    "sim_mode": "monte_carlo" | "poisson_binomial",
    "n_simulations": <int>,
    "random_seed": <int | null>,
    "tie_rule": "half" | "strict",
    "cat_list": ["<cat>", ...],
    "cat_inverse_list": ["<cat>", ...],
    "scoring_event": "sum(category_points) >= cat_win_threshold",
    "expected_cats_won_unit": "category_points",
    "rng_library_version_and_draw_order": <string | null>,
    "projection_period_as_of_and_sources": <object>,
    "distribution_parameters_and_overrides": <object>,
    "correlation_assumptions": <object>,
    "monte_carlo_stderr": <float | null>   // sqrt(p(1-p)/N); null for PB mode
  }
}
```

---

## Worked Example: Yahoo MLB 10-Cat

**Synthetic model check**: a final-period independent-normal projection, not a live forecast or recommended count distribution. Categories are: `R, HR, RBI, SB, OBP` (hitting) and `K, ERA, WHIP, QS, SV` (pitching). The supplied event requires at least 6 strict category wins. ERA and WHIP are inverse.

### Input

```json
{
  "cat_list": ["R", "HR", "RBI", "SB", "OBP", "K", "ERA", "WHIP", "QS", "SV"],
  "cat_win_threshold": 6,
  "cat_inverse_list": ["ERA", "WHIP"],
  "n_simulations": 10000,
  "random_seed": 42,
  "tie_rule": "strict",

  "our_per_cat_projection": {
    "R":    {"mean": 42.0,  "stddev": 8.0},
    "HR":   {"mean": 12.0,  "stddev": 3.5},
    "RBI":  {"mean": 40.0,  "stddev": 9.0},
    "SB":   {"mean": 6.0,   "stddev": 2.5},
    "OBP":  {"mean": 0.335, "stddev": 0.015},
    "K":    {"mean": 55.0,  "stddev": 10.0},
    "ERA":  {"mean": 3.85,  "stddev": 0.45},
    "WHIP": {"mean": 1.22,  "stddev": 0.08},
    "QS":   {"mean": 4.0,   "stddev": 1.5},
    "SV":   {"mean": 2.0,   "stddev": 1.2}
  },

  "opp_per_cat_projection": {
    "R":    {"mean": 38.0,  "stddev": 7.0},
    "HR":   {"mean": 14.0,  "stddev": 4.0},
    "RBI":  {"mean": 41.0,  "stddev": 8.0},
    "SB":   {"mean": 4.0,   "stddev": 2.0},
    "OBP":  {"mean": 0.328, "stddev": 0.014},
    "K":    {"mean": 50.0,  "stddev": 9.0},
    "ERA":  {"mean": 4.10,  "stddev": 0.50},
    "WHIP": {"mean": 1.28,  "stddev": 0.09},
    "QS":   {"mean": 3.0,   "stddev": 1.4},
    "SV":   {"mean": 5.0,   "stddev": 1.5}
  }
}
```

### Per-Cat Win Probability — Poisson-Binomial Closed Form

For each cat, compute `margin_mean / combined_stddev` and apply `Φ` (standard normal CDF). Negate margin for inverse cats.

| Cat | Our μ | Opp μ | Margin μ (raw) | Inverse? | Final margin μ | σ_combined | z = μ/σ | p = Φ(z) |
|-----|-------|-------|---------------|----------|---------------|-----------|--------|----------|
| R | 42.0 | 38.0 | +4.0 | no | +4.0 | √(64+49)=10.63 | 0.376 | **0.647** |
| HR | 12.0 | 14.0 | -2.0 | no | -2.0 | √(12.25+16)=5.32 | -0.376 | **0.353** |
| RBI | 40.0 | 41.0 | -1.0 | no | -1.0 | √(81+64)=12.04 | -0.083 | **0.467** |
| SB | 6.0 | 4.0 | +2.0 | no | +2.0 | √(6.25+4)=3.20 | 0.625 | **0.734** |
| OBP | 0.335 | 0.328 | +0.007 | no | +0.007 | √(0.000225+0.000196)=0.0205 | 0.341 | **0.633** |
| K | 55.0 | 50.0 | +5.0 | no | +5.0 | √(100+81)=13.45 | 0.372 | **0.645** |
| ERA | 3.85 | 4.10 | -0.25 | **yes** | +0.25 | √(0.2025+0.25)=0.672 | 0.372 | **0.645** |
| WHIP | 1.22 | 1.28 | -0.06 | **yes** | +0.06 | √(0.0064+0.0081)=0.120 | 0.499 | **0.691** |
| QS | 4.0 | 3.0 | +1.0 | no | +1.0 | √(2.25+1.96)=2.053 | 0.487 | **0.687** |
| SV | 2.0 | 5.0 | -3.0 | no | -3.0 | √(1.44+2.25)=1.921 | -1.562 | **0.059** |

Using unrounded probabilities (the table is rounded):

- `expected_cats_won = 5.5612055784`, the sum of ten probabilities.
- `variance_estimate = 2.0756261575`, their Bernoulli variance sum.
- The recurrence gives `P(T >= 6) = 0.5260912481`.

### Reproducible Monte Carlo comparison

Use Python `random.Random(42).gauss`, 10,000 simulations, category order shown above. For each simulation, loop over categories and draw our value then the opponent's; invert ERA/WHIP margins and count strict wins. Record the Python/RNG version when reproducing.

| Metric | Monte Carlo | Poisson-binomial |
|---|---|---|
| `matchup_win_probability` | .5172 | .526091 |
| `expected_cats_won` | 5.5455 | 5.561206 |
| `variance_estimate` | 2.088139 | 2.075626 |
| `per_cat_win_probability["R"]` | 0.6436 | 0.646649 |
| `per_cat_win_probability["HR"]` | 0.3528 | 0.353351 |
| `per_cat_win_probability["RBI"]` | 0.4668 | 0.466908 |
| `per_cat_win_probability["SB"]` | 0.7327 | 0.733914 |
| `per_cat_win_probability["OBP"]` | 0.6415 | 0.633508 |
| `per_cat_win_probability["K"]` | 0.6418 | 0.644922 |
| `per_cat_win_probability["ERA"]` | 0.6395 | 0.644922 |
| `per_cat_win_probability["WHIP"]` | 0.6827 | 0.690854 |
| `per_cat_win_probability["QS"]` | 0.6841 | 0.687002 |
| `per_cat_win_probability["SV"]` | 0.0600 | 0.059175 |

All tie probabilities are zero under these nondegenerate continuous normal models. MC's estimated SE is about .004997; the probability difference .008891 is within two SE. Both methods use the same independence assumptions. The variance difference is sampling variation, not evidence that MC introduced real correlations. Normal-support concerns remain for low counts; changing to Poisson changes the model and is not an identical-input cross-check.

This is a close matchup. Downstream policies receive the unrounded result, uncertainty and scoring metadata; do not invent a fixed risk posture. The SV strict-win probability is about .059 under this illustrative model, not a universal probability for a two-versus-five saves matchup.

### First actual trace from this draw order

```json
{
  "sim_index": 0,
  "our_draws": {
    "R": 40.84727736337657,
    "HR": 11.610394484513181,
    "RBI": 38.85170544595402,
    "SB": 6.830795860169288,
    "OBP": 0.3317456197378221,
    "K": 57.32297736906721,
    "ERA": 4.145486428059401,
    "WHIP": 1.1609342718124143,
    "QS": 4.369513292816803,
    "SV": 2.0499882366840607
  },
  "opp_draws": {
    "R": 36.78967479767937,
    "HR": 16.807934900395452,
    "RBI": 29.02117268527234,
    "SB": 3.4653250430056635,
    "OBP": 0.32962238701381197,
    "K": 60.47202817939228,
    "ERA": 4.155253588721916,
    "WHIP": 1.1886803869261056,
    "QS": 4.835513158085668,
    "SV": 4.840515059343824
  },
  "cat_wins": {
    "R": 1,
    "HR": 0,
    "RBI": 1,
    "SB": 1,
    "OBP": 1,
    "K": 0,
    "ERA": 1,
    "WHIP": 1,
    "QS": 0,
    "SV": 0
  },
  "cats_won": 6,
  "matchup_won": true
}
```

---

## Per-Cat Projection Worksheet

Use this to assemble `{mean, stddev}` inputs for each side when integrating with a roster-based projection system.

For counting categories, final mean is observed total plus expected remaining production. Use each per-game or per-opportunity rate exactly once with matching volume; do not multiply projected total PA by games again. For Poisson remaining counts, preserve the observed total as `offset` rather than resampling it.

| Cat | Remaining production source | Required uncertainty/source checks |
|---|---|---|
| R, HR, RBI, SB | Sourced per-PA rate × projected remaining PA, or per-game rate × games | Do not use an uncalibrated 0–100 quality score as a multiplier |
| K | K per inning × projected remaining innings | Include starter/reliever dispersion and dependence |
| QS | Sum of per-start QS probabilities | Model Bernoulli starts; do not replace unknown variance with a tiny floor |
| SV | Supported save-opportunity/conversion model | Role certainty units and count support must be explicit |
| OBP | Actual plus projected on-base numerator / actual scoring denominator | Denominator is from scoring definition, not automatically all PA |
| ERA | 9 × total earned runs / total innings | Convert outs to innings; model final-ratio uncertainty |
| WHIP | Total walks + hits / total innings | Preserve observed numerator/denominator and minimum rules |

A simple fixed-volume rate model gives `SD(final ratio)=sqrt(n_remaining*v)/(n_observed+n_remaining)`. Use it only with the stated independent-observation assumptions. Otherwise supply a calibrated or simulated final-ratio distribution. Unknown numerator/volume or unsupported forfeits block the affected probability. See [methodology](methodology.md#ratio-category-volume-weighting).

---

## Sim Trace Audit Format

The optional `sim_trace` field returns the first 100 sims for caller-side audit. Each entry lets the caller:
1. Verify that inverse-cat handling was applied correctly (check that ERA margin was flipped).
2. Reproduce the cats_won count from the per-cat draws.
3. Spot-check the distribution of a specific cat's draws against the input `{mean, stddev}`.

Trace format (per sim):
```
{
  "sim_index": int,                       // 0 .. 99
  "our_draws":  dict[cat, float],         // sampled value per cat; null for resolved override
  "opp_draws":  dict[cat, float],
  "cat_wins":   dict[cat, 0.0|0.5|1.0],   // 0.5 only if tie_rule="half" and tie occurred
  "cats_won":   float,                    // sum of cat_wins values
  "matchup_won": bool                     // cats_won >= cat_win_threshold
}
```

---

## Mode Comparison Template

Use this when the caller wants both outputs side-by-side for decision-making:

| Metric | Monte Carlo | Poisson-Binomial | Delta | Notes |
|--------|------------|------------------|-------|-------|
| `matchup_win_probability` | ____ | ____ | ____ | About 2·MC_stderr usually, only for compatible models |
| `expected_cats_won` | ____ | ____ | ____ | Should match closely (PB is exact under independence) |
| `variance_estimate` | ____ | ____ | ____ | MC may fluctuate above or below PB |
| Runtime | ____ ms | ____ ms | ____ | Measure the actual implementation |
| Determinism | seeded | exact | — | PB is deterministic for the same implementation |

**Default recommendation**: report Monte Carlo as the primary result, include Poisson-binomial as a sanity-check cross-value. Compare only compatible distributions, scoring and independence. A discrepancy may be sampling variation; persistent differences require investigation. PB is not a compatible check for half scoring or modeled dependence.
