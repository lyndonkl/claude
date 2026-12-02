# Bayesian Analysis: Feature Adoption Forecast

This is a synthetic worked calculation. All histories, survey results, adjustments and likelihoods below are assumed for illustration, not cited empirical estimates. They do not establish an actionable launch forecast without validation.

## Question

**Hypothesis**: New sharing feature will achieve >20% adoption within 3 months of launch

**Estimating**: P(adoption >20%)

**Timeframe**: 3 months post-launch (results measured at month 3)

**Matters because**: Need 20% adoption to justify ongoing development investment. Below 20%, we should sunset the feature and reallocate resources.

---

## Prior Belief (Before Evidence)

### Base Rate

What's the general frequency of similar features achieving >20% adoption?

- **Reference class**: Previous features we've launched in this product category
- **Historical data**:
  - Last 8 features launched: 5 achieved >20% adoption (62.5%)
  - Industry benchmarks: Social sharing features average 15-25% adoption
  - Our product has higher engagement than average
- **Base rate**: 60%

### Adjustments

How is this case different from the base rate?

- **Factor 1: Feature complexity** - This feature is simpler than average (+5%)
  - Previous successful features averaged 3 steps to use
  - This feature is 1-click sharing
  - Simpler features historically perform better

- **Factor 2: Market timing** - Competitive pressure is high (-10%)
  - Two competitors launched similar features 6 months ago
  - Early adopters may have already switched to competitors
  - Late-to-market features typically see 15-20% lower adoption

- **Factor 3: User research signals** - Strong user request (+10%)
  - Feature was #2 most requested in last user survey (450 responses)
  - 72% said they would use it "frequently" or "very frequently"
  - Strong stated intent typically correlates with 40-60% actual usage

### Prior Probability

**P(H) = 65%**

**Justification**: Starting from 60% base rate, adjusted upward for simplicity (+5%) and strong user signals (+10%), adjusted down for late market entry (-10%). Net effect: 65% prior confidence that adoption will exceed 20%.

**Sensitivity range**: 55% to 75% is an assumed prior range for exploration, not a confidence or credible interval.

---

## Evidence

**What was observed**: Beta test with 200 users showed 35% adoption (70 users actively used feature)

**Defined evidence event E**: The pre-specified beta signal is positive when at least 30% of 200 beta participants adopt. The observed 70/200 satisfies E. The event is not "exactly 70 adopters"; changing the event would require different likelihoods.

### Likelihoods

Assume `P(E|H)=0.75` and `P(E|¬H)=0.15`, so LR=5. These inputs describe a hypothetical predictive model linking beta selection to production adoption. They are not inferred from the observed 70/200 or from an asserted beta-to-production multiplier. For a real forecast, supply relevant historical validation or a sampling model with within-hypothesis adoption distributions and selection effects. If those inputs are missing, leave the posterior unassessed or report an explicitly hypothetical sensitivity calculation.

The assumed signal is five times as likely under H as under ¬H. Whether that model describes this product is a separate evidence question.

---

## Bayesian Update

### Calculation

**Using odds form** (simpler for this case):

```
Prior Odds = P(H) / P(¬H) = 65% / 35% = 13/7

Likelihood Ratio = 5.0

Posterior Odds = Prior Odds × LR = (13/7) × 5 = 65/7

Posterior Probability = Posterior Odds / (1 + Posterior Odds)
                      = 65/72
                      = 90.3%
```

**Verification using probability form**:

```
P(E) = [P(E|H) × P(H)] + [P(E|¬H) × P(¬H)]
P(E) = [75% × 65%] + [15% × 35%]
P(E) = 48.75% + 5.25% = 54%

P(H|E) = [P(E|H) × P(H)] / P(E)
P(H|E) = [75% × 65%] / 54%
P(H|E) = 48.75% / 54% = 90.3%
```

### Posterior Probability

**P(H|E) = 90%**

### Change in Belief

- **Prior**: 65%
- **Posterior**: 90%
- **Change**: +25 percentage points
- **Interpretation**: Evidence strongly supports hypothesis. Beta test results meaningfully increased confidence that production adoption will exceed 20%.

---

## Sensitivity Analysis

**How sensitive is posterior to inputs?**

### If Prior was different:

| Prior | Posterior | Note |
|-------|-----------|------|
| 50% | 83% | Even starting at coin-flip, evidence pushes to high confidence |
| 75% | 94% | Higher prior → very high posterior |
| 40% | 77% | Lower prior → still high confidence |

**Finding**: Posterior is somewhat robust. Evidence is strong enough that even with priors ranging from 40-75%, posterior stays in 77-94% range.

### If P(E|H) was different:

| P(E\|H) | LR | Posterior | Note |
|---------|-----|-----------|------|
| 60% | 4.0 | 88% | Less diagnostic evidence → still high confidence |
| 85% | 5.67 | 91% | More diagnostic evidence → very high confidence |
| 50% | 3.33 | 86% | Weaker evidence → moderate-high confidence |

**Finding**: Posterior is moderately sensitive to P(E|H), but stays above 80% across plausible range.

### If P(E|¬H) was different:

| P(E\|¬H) | LR | Posterior | Note |
|----------|-----|-----------|------|
| 25% | 3.0 | 85% | Less diagnostic → still high confidence |
| 10% | 7.5 | 93% | More diagnostic → very high confidence |
| 30% | 2.5 | 82% | Weak evidence → moderate confidence |

**Finding**: Posterior is sensitive to P(E|¬H). If beta-to-production drop is common (higher P(E|¬H)), confidence decreases meaningfully.

**Robustness**: These one-at-a-time assumed scenarios produce about 77–94%, crossing an 80% decision threshold. They neither bound joint input uncertainty nor establish a credible/confidence interval. A real decision requires validated likelihoods and an explicit payoff/constraint model.

---

## Calibration Check

Calibration is **unassessed**: this example supplies no resolved forecast set. The computed 90.28% is conditional on the assumed model. Do not reduce it to 85–90% because it feels extreme; revise a justified input or show the resulting sensitivity scenario. For example, changing only P(E|¬H) to 25% gives 84.78%, a different conditional calculation.

Record the event definition, horizon and model inputs now. After resolution, retain the outcome and assess calibration across a suitable set of comparable forecasts, with sample size and uncertainty. A single successful launch would not certify calibration.

---

## Limitations & Assumptions

**Key assumptions**:

1. **The beta-to-production transfer model is valid**
   - Assumption: The hypothetical likelihood model captures selection and novelty effects; no universal engagement multiplier is established here
   - Risk: If beta users are much more engaged (3x), production adoption could be lower
   - Impact: Could invalidate high posterior

2. **No major bugs or UX issues in production**
   - Assumption: Production experience will match beta experience
   - Risk: Unforeseen technical issues could crater adoption
   - Impact: Would make evidence misleading

3. **Competitive landscape stays stable**
   - Assumption: No major competitor moves in next 3 months
   - Risk: Competitor could launch superior version
   - Impact: Could reduce adoption below 20% despite strong beta

4. **Beta sample size is sufficient (n=200)**
   - Assumption: 200 users is enough to estimate adoption
   - Under independent Bernoulli sampling, the approximate Wald 95% interval for beta adoption is 35%±6.6 percentage points; this does not cover selection bias or production transfer
   - Impact: True beta adoption could be 28-42%, adding uncertainty

**What could invalidate this analysis**:

- **Major product changes**: If we significantly alter the feature post-beta, beta results become less predictive
- **Different user segment**: If we launch to a different user segment than beta testers, adoption patterns may differ
- **Seasonal effects**: If beta ran during high-engagement season and launch is during low season
- **Discovery/onboarding issues**: If users don't discover the feature in production (beta users were explicitly invited)

**Uncertainty**:

- **Most uncertain about**: P(E|¬H) = 15% - How often do features with ≤20% production adoption produce the pre-specified positive beta event (at least 30%, or 60 of 200 adopters)?
  - This is the key assumption
  - If this is actually 25–30%, posterior falls to approximately 82.3–84.8%
  - Recommendation: Review historical beta-to-production conversion data

- **Could be wrong if**:
  - Beta users are much more engaged than typical users (>2x multiplier)
  - Novelty effect in beta wears off quickly in production
  - Production launch has poor discoverability/onboarding

---

## Decision Implications

**Conditional result:** 90.28% under the assumed prior/likelihoods. This crosses an assumed80% probability threshold in the central case, but the one-at-a-time prior 40% case gives 76.92% and fails that threshold. Do not call the decision robust across the displayed scenarios. Probability alone does not determine action; supply costs, benefits, constraints and the actual decision rule.

**Recommended action for this example:** validate the likelihood/transfer model and decision inputs before presenting a launch recommendation as evidence-backed.

**Monitoring plan:** Define adoption's population, denominator and measurement window. Predefine interim targets from a justified rollout curve; dividing a three-month endpoint by three does not create a week-one target. Use new observations through their conditional likelihoods, accounting for overlap with earlier data. At month 3, resolve H as true only if adoption is strictly greater than 20%; equality belongs to ¬H. Retain all outcomes for later evaluation.

**Next evidence to gather**:

- **Historical beta-to-production conversion rates**: Review last 5-10 feature launches to calibrate P(E|¬H) more accurately
- **User segment analysis**: Compare beta user demographics to production user base
- **Competitive feature adoption**: Check competitors' sharing feature adoption rates
- **Early production data**: After 1 week of production, use actual adoption data for next Bayesian update

**What would change our mind**:

- **Week 1 adoption below a predefined target**: Investigate and update only with the corresponding conditional likelihood model; no automatic posterior penalty
- **Competitor launches superior feature**: Would need to recalculate with new competitive landscape
- **Discovery of major beta sampling bias**: If beta users are 5x more engaged, would significantly reduce confidence

---

## Meta: Forecast Quality Assessment

The arithmetic can be checked, but the synthetic inputs and unresolved outcome do not justify a passing real-world forecast score. Mark prior and likelihood validation unavailable, calibration unassessed, and decision readiness incomplete. Preserve the calculation as a worked example and request actual reference data and a decision model before use.
