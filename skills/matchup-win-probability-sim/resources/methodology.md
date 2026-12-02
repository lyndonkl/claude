# Matchup Win Probability Simulator — Methodology

Apply the validated input and output contracts in [SKILL.md](../SKILL.md). Execute calculations with an available computation tool; this document is a method, not a callable runtime.

## Table of Contents
- [Monte Carlo Formalization](#monte-carlo-formalization)
- [Poisson-Binomial Recurrence](#poisson-binomial-recurrence)
- [Inverse Category Handling](#inverse-category-handling)
- [Ratio Category Volume Weighting](#ratio-category-volume-weighting)
- [Threshold Application and Tie Rules](#threshold-application-and-tie-rules)
- [Variance Estimation](#variance-estimation)
- [Correlated Categories](#correlated-categories)
- [Non-Normal Distributions](#non-normal-distributions)
- [Reproducibility and Seeding](#reproducibility-and-seeding)
- [When to Use Which Mode](#when-to-use-which-mode)

## Monte Carlo Formalization

Let N be the number of categories, S the number of simulations, and K the supplied minimum category score for the requested event. Every mean is the final-period mean; observed counts are fixed, not resampled.

For each simulation:
1. Draw each team's outcomes from the validated distribution. Independent normals use `(mean, stddev)`; independent shifted Poisson counts use `offset + Poisson(mean-offset)`. With zero variance return the deterministic value. Correlated normal draws use the joint model below; other combinations require a separately specified supported model.
2. Compute `margin = our_draw - opp_draw`, negated for inverse categories. For a resolved override, skip its draws and set the documented outcome directly; those categories do not require a fake projection.
3. Record strict-win indicator W, tie indicator H, and score Q = W + tH, where t=.5 for half scoring and 0 for strict scoring.
4. Sum category points T = sum(Q), and record Z = 1[T >= K].

Aggregate:

```
matchup_win_probability    = mean(Z)
per_cat_win_probability[c] = mean(W[c])
per_cat_tie_probability[c] = mean(H[c])
per_cat_expected_points[c] = mean(Q[c])
expected_cats_won          = mean(T)  # legacy name: expected category points
variance_estimate         = sum((T - mean(T))**2) / (S-1)
```

Thus half scoring does not change the meaning of `per_cat_win_probability`. Equal deterministic inputs have strict-win probability 0, tie probability 1 and expected points .5 under half scoring. Only continuous, nondegenerate symmetric margins have strict-win probability .5 and tie probability 0.

Estimated MC standard error is `sqrt(p_hat*(1-p_hat)/S)`. At p=.5 it is approximately .01581, .005 and .00158 for S=1,000, 10,000 and 100,000. These are sampling standard errors, not guaranteed decimal accuracy or model-error bounds. All-success/all-failure samples need a boundary-aware interval or an explicit finite-sample limitation.

## Poisson-Binomial Recurrence

PB requires independent **binary strict wins**, `tie_rule=strict`, and no correlation matrix. It cannot consume expected half-points as Bernoulli probabilities. A tied category counts as zero here. Validate K as an integer in [1,N]; unsupported thresholds are errors, not silent reinterpretations.

### Per-category probabilities

For independent normal outcomes with positive combined variance:

```
s = hypot(our_stddev, opp_stddev)
m = our_mean - opp_mean
if inverse: m = -m
p_win = Phi(m/s)
p_tie = 0
```

If s=0, compare the means exactly: positive oriented margin gives `(p_win,p_tie)=(1,0)`, zero gives `(0,1)`, negative gives `(0,0)`. Do not divide by zero or substitute an invented noise floor. For Poisson counts use the discrete tail described below. Resolved win/tie/loss overrides give probabilities (1,0), (0,1), or (0,0).

### Recurrence

Initialize `P_0(0)=1`, other entries zero. For each category i:

```
P_i(k) = P_{i-1}(k)*(1-p_i) + P_{i-1}(k-1)*p_i
matchup_win_probability = sum(P_N(k) for k >= K)
expected_cats_won = sum(p_i)
variance_estimate = sum(p_i*(1-p_i))
```

Use an unmodified previous row or descending in-place updates; preserve unrounded probabilities. The recurrence is O(N²), exact under the supplied independent Bernoulli model up to numerical error. This is not proof the input model is empirically accurate. Runtime depends on implementation and hardware.

## Inverse Category Handling

Keep actual values in natural units, then invert the comparison margin: ERA 3.85 versus 4.10 has margin −.25, inverted to +.25. For normals this also means negating the mean margin before Phi. Do not negate Poisson intensities or silently change covariance signs at ingest.

A useful direction check uses unequal deterministic values: lower ERA must win, higher ERA must lose. Equal nondegenerate normal distributions have analytic probability .5, but that symmetric test alone cannot reveal a sign-flip error. Seeded MC estimates fluctuate around .5; they are not required to equal it exactly.

## Ratio Category Volume Weighting

The caller supplies a model for the **final** scoring ratio. Counts add; ratios do not. Combine observed and remaining numerator/denominator contributions according to the scoring definition. Convert baseball innings from outs, not decimal baseball notation. If the denominator is zero or unavailable, return unassessed rather than fabricate a ratio.

For a simple fixed-denominator model with an observed numerator A and denominator n0, n independent remaining observations, and per-observation variance v:

```
final_ratio = (A + remaining_numerator) / (n0+n)
SD(final_ratio) = sqrt(n*v) / (n0+n)
```

Scale numerator units appropriately (for example ERA per nine innings). This tends to zero when no uncertainty remains. `sqrt(v/n)` is the SD of the **remaining-only** sample rate, not the final rate after fixed observations. Random volumes, heterogeneous players and dependent outcomes need their own model or simulation; do not apply the simple formula as universal.

For a Bernoulli proportion with p=.33, per-observation SD is `sqrt(.33*.67)≈.4702`, not an unexplained .15. Illustratively, n0=100 observed and n=100 remaining gives final-rate SD `sqrt(100*.33*.67)/200≈.02351`. These synthetic assumptions are not a baseball calibration.

Minimum-volume penalties come from the actual league rules. A confirmed outcome may use `category_outcome_overrides`; stochastic eligibility requires joint volume/scoring simulation or a blocked probability. Never freeze a forfeited category at a fictitious rate or substitute a punitive 99.9 mean.

## Threshold Application and Tie Rules

The supported event is `T >= K`, with T the category-point total. K must be supplied with the scoring contract. Under strict category scoring T is integral; under half scoring it has .5 increments. Require K in the corresponding supported grid and (0,N].

Do not assume that “half ties” plus six points equals every league's matchup-win rule. For example, if winning means **more than half** of ten category points, T=5.5 is a win and K=5.5 implements that event; K=6 answers a different event. If tied categories are omitted from a wins-versus-losses comparison or special tiebreakers apply, derive an equivalent event explicitly or use a compatible scorer outside this method.

`P(win or tie)` requires the actual matchup tie condition. It is not universally `P(T >= K-.5)`. Do not reconstruct a half-point score distribution from marginal strict-win probabilities using binary PB. The binary category-allocation consumer must reject fractional-scoring scenarios unless separately extended.

## Variance Estimation

`variance_estimate` is variance of category points T, not variance of the probability estimator. MC uses the sample estimator with denominator S−1. PB uses `sum(p*(1-p))` under independent strict scoring.

For half scoring, `E[Q]=p_win+.5*p_tie` and `Var(Q)=p_win+.25*p_tie-E[Q]²`; across independent categories sum these variances. With dependence add `2*sum(Cov(Q_i,Q_j))`. MC captures the covariance only if it samples a model containing that dependence.

Independent binary population variance lies in [0,N/4]. With dependence and T in [0,N], the general population bound is N²/4. A fixed lower bound such as .5 is invalid for deterministic outcomes, and N/4 is not the correlated bound. Sample estimates have finite-sample variation.

`meta.monte_carlo_stderr` describes the estimator's standard error, null for PB. PB still has model and input uncertainty even without MC sampling error.

## Correlated Categories

`cat_correlation_matrix` is a finite NxN, symmetric, PSD matrix R with unit diagonal and entries in [−1,1], ordered by `cat_list`. It describes **within-team natural-unit normal outcomes**, with the same R assumed for both sides; the teams are independent in this model. State these assumptions. Estimated MLB/NBA/NHL correlations require sourced data, not a default coefficient.

Construct:

```
Sigma_us = diag(sd_us) @ R @ diag(sd_us)
Sigma_op = diag(sd_op) @ R @ diag(sd_op)
```

For positive definite covariance, Cholesky is valid. For singular PSD covariance (including deterministic rows), use an eigen/square-root factorization or a library's supported singular-normal sampler. Reject materially negative eigenvalues; tiny numerical roundoff handling must be bounded and documented, not an arbitrary variance floor. See [SciPy's multivariate-normal contract](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.multivariate_normal.html).

Draw separate standard-normal vectors for each team, form natural-unit outcomes with the appropriate factor, then invert comparison margins. The margin covariance is `Sigma_us+Sigma_op`. Remove resolved-override categories from the sampled vector using the corresponding principal covariance submatrix; their documented deterministic scores are added directly. Their trace draws are null.

This method does not define a joint Poisson/correlated-normal copula. Reject a non-null matrix with non-normal families, or require an explicit compatible extension. Never discard requested correlation in PB.

Positive covariance of category scores increases their sum's variance; input correlations do not imply a fixed shift in matchup-tail probability, especially across inverse categories. Recompute the actual event instead of adding a fixed percentage adjustment.

## Non-Normal Distributions

Low-count categories may need discrete support. Normal approximation can put mass on negative values; disclose it rather than silently clip it. Poisson is appropriate only under its supported assumptions: variance equals the remaining mean. Overdispersed or bounded counts need another explicitly supported distribution, not a claim that normal/Poisson is automatically adequate.

### Shifted Poisson input

For each side, input `mean` is final expected total, `offset` is the observed nonnegative integer count, and lambda=`mean-offset` is the nonnegative remaining intensity. Require `stddev²≈lambda` within a declared numerical tolerance. At lambda=0 the remaining draw is exactly zero. The MC draw is `offset+Poisson(lambda)`; use a real available RNG implementation and record it. Do not ignore a conflicting supplied stddev.

### Strict-win probabilities for PB

For independent remaining counts U~Poisson(a), V~Poisson(b), let d=our_offset−opp_offset. The final margin is D=d+U−V.

- Higher is better: `p_win=P(U−V > −d)`.
- Lower is better: `p_win=P(U−V < −d)`.
- `p_tie=P(U−V = −d)`.

Use the appropriate discrete tail/PMF (Skellam for positive a,b) or a direct Poisson sum with a stated tail-error tolerance; handle zero intensities directly because some Skellam libraries require both positive. See [SciPy's Skellam definition](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.skellam.html). This is a valid source of Bernoulli win probabilities for PB; PB is not restricted to Phi.

If an explicitly labeled normal approximation to integer D is chosen, higher-is-better strict wins use continuity boundary **+.5**: `p_win≈Phi((E[D]-.5)/SD[D])`; lower-is-better uses **−.5**: `p_win≈Phi((-E[D]-.5)/SD[D])`. The previous +.5 numerator would include the wrong tie boundary. Do not call this exact, and do not use it at zero variance.

## Reproducibility and Seeding

Use a fresh local RNG for every MC run, seeded before any draws. Record the RNG library/version, generator, draw order, seed, category order, distribution parameters, covariance assumptions and scoring contract. A seed alone does not specify identical samples across libraries or implementations.

The worked example uses Python `random.Random(42).gauss` with nested loops: simulation, category, our draw, opponent draw. All draws use that local generator. Production implementations may use another supported library but must record the actual method; never claim an illustrative trace came from a run.

PB is deterministic for a fixed implementation/input. Its numerical agreement across libraries is tolerance-based, not a universal bit-exact guarantee.

## When to Use Which Mode

| Situation | Compatible method |
|---|---|
| Audit trace, half-point ties | MC |
| Correlated normal outcomes | MC with the documented matrix model |
| Independent normal or shifted Poisson, strict category wins | MC or PB |
| Optimizer inner loop with independent binary outcomes | PB |
| Unknown dispersion, unsupported scoring or dependence | Block and name the needed model/input |

Compare modes only when their distributions, outcomes, rounding, independence and scoring assumptions match. Under compatible assumptions, estimated probabilities should usually be within about two MC standard errors, but occasional larger sampling deviations occur. Repeat/review unexplained persistent discrepancies; do not attribute them to correlation that the MC never modeled. MC variance can fluctuate above or below PB variance. No fixed runtime speedup or universal PB empirical error percentage is promised.

## Worked mini-example of the PB recurrence

Say N=3 cats with win probs `p = [0.6, 0.5, 0.4]`, threshold `K=2`.

**Step by step**:
- `P_0 = [1, 0, 0, 0]` (indices 0..3)
- i=1 (p=0.6):
  - `P_1[0] = 1 × 0.4 = 0.4`
  - `P_1[1] = 0 × 0.4 + 1 × 0.6 = 0.6`
  - `P_1 = [0.4, 0.6, 0, 0]`
- i=2 (p=0.5):
  - `P_2[0] = 0.4 × 0.5 = 0.20`
  - `P_2[1] = 0.6 × 0.5 + 0.4 × 0.5 = 0.50`
  - `P_2[2] = 0 × 0.5 + 0.6 × 0.5 = 0.30`
  - `P_2 = [0.20, 0.50, 0.30, 0]`
- i=3 (p=0.4):
  - `P_3[0] = 0.20 × 0.6 = 0.12`
  - `P_3[1] = 0.50 × 0.6 + 0.20 × 0.4 = 0.38`
  - `P_3[2] = 0.30 × 0.6 + 0.50 × 0.4 = 0.38`
  - `P_3[3] = 0 × 0.6 + 0.30 × 0.4 = 0.12`
  - `P_3 = [0.12, 0.38, 0.38, 0.12]`

Validation: sum = 1.00 ✓

Results:
- `matchup_win_probability = P(T ≥ 2) = 0.38 + 0.12 = 0.50`
- `expected_cats_won = 0.6 + 0.5 + 0.4 = 1.50`
- `variance_estimate = 0.6×0.4 + 0.5×0.5 + 0.4×0.6 = 0.24 + 0.25 + 0.24 = 0.73`

Sanity: `E[T] = Σ k × P_3[k] = 0×0.12 + 1×0.38 + 2×0.38 + 3×0.12 = 1.50` ✓
