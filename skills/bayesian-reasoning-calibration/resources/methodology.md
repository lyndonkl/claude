# Bayesian Reasoning & Calibration Methodology

## Bayesian Reasoning Workflow

Copy this checklist and track your progress:

```
Bayesian Reasoning Progress:
- [ ] Step 1: Define hypotheses and assign priors
- [ ] Step 2: Assign likelihoods for each evidence-hypothesis pair
- [ ] Step 3: Compute posteriors and update sequentially
- [ ] Step 4: Check for dependent evidence and adjust
- [ ] Step 5: Validate calibration and check for bias
```

**Step 1: Define hypotheses and assign priors**

Define a mutually exclusive, exhaustive hypothesis partition (including Other when needed), and assign finite nonnegative prior probabilities that sum to 1. Overlapping causes need a joint-state model, not a table that normalizes them as exclusive. See [Multiple Hypothesis Updates](#multiple-hypothesis-updates) for structuring priors with justifications.

**Step 2: Assign likelihoods for each evidence-hypothesis pair**

For each hypothesis, define P(Evidence|Hypothesis) based on how likely the evidence would be if that hypothesis were true. See [Multiple Hypothesis Updates](#multiple-hypothesis-updates) for likelihood assessment techniques.

**Step 3: Compute posteriors and update sequentially**

Calculate posterior probabilities using Bayes' theorem, then chain updates for sequential evidence. See [Sequential Evidence Updates](#sequential-evidence-updates) for multi-stage updating process.

**Step 4: Check for dependent evidence and adjust**

Identify whether evidence items are independent or correlated, and use conditional likelihoods if needed. See [Handling Dependent Evidence](#handling-dependent-evidence) for dependence detection and correction.

**Step 5: Validate calibration and check for bias**

Track forecasts over time and compare stated probabilities to actual outcomes using calibration curves and Brier scores. See [Calibration Techniques](#calibration-techniques) for debiasing methods and metrics.

---

## Multiple Hypothesis Updates

### Problem: Choosing Among Many Hypotheses

Often you have 3+ competing hypotheses and need to update all simultaneously.

**Synthetic single-primary-cause example:** Assume these hypotheses are mutually exclusive for this exercise; real incidents may have several causes. All numerical priors/likelihoods are illustrative inputs, not measurements.
- H1: Bug in payment processor code
- H2: Database connection timeout
- H3: Third-party API outage
- H4: DDoS attack

### Approach: Compute Posterior for Each Hypothesis

**Step 1: Assign prior probabilities** (must sum to 1)

| Hypothesis | Prior P(H) | Justification |
|------------|-----------|---------------|
| H1: Payment bug | 0.30 | Common issue, recent deploy |
| H2: DB timeout | 0.25 | Has happened before |
| H3: API outage | 0.20 | Dependency on external service |
| H4: DDoS | 0.10 | Rare but possible |
| H5: Other | 0.15 | Catch-all for unknowns |
| **Total** | **1.00** | Must sum to 1 |

**Step 2: Define likelihood for each hypothesis**

Evidence E: "500 errors only on payment endpoint"

| Hypothesis | P(E\|H) | Justification |
|------------|---------|---------------|
| H1: Payment bug | 0.80 | Bug would affect payment specifically |
| H2: DB timeout | 0.30 | Would affect multiple endpoints |
| H3: API outage | 0.70 | Payment uses external API |
| H4: DDoS | 0.50 | Could target any endpoint |
| H5: Other | 0.20 | Generic catch-all |

**Step 3: Compute P(E)** (marginal probability)

```
P(E) = Σ [P(E|Hi) × P(Hi)] for all hypotheses

P(E) = (0.80 × 0.30) + (0.30 × 0.25) + (0.70 × 0.20) + (0.50 × 0.10) + (0.20 × 0.15)
P(E) = 0.24 + 0.075 + 0.14 + 0.05 + 0.03
P(E) = 0.535
```

**Step 4: Compute posterior for each hypothesis**

```
P(Hi|E) = [P(E|Hi) × P(Hi)] / P(E)

P(H1|E) = (0.80 × 0.30) / 0.535 = 0.24 / 0.535 = 0.449 (44.9%)
P(H2|E) = (0.30 × 0.25) / 0.535 = 0.075 / 0.535 = 0.140 (14.0%)
P(H3|E) = (0.70 × 0.20) / 0.535 = 0.14 / 0.535 = 0.262 (26.2%)
P(H4|E) = (0.50 × 0.10) / 0.535 = 0.05 / 0.535 = 0.093 (9.3%)
P(H5|E) = (0.20 × 0.15) / 0.535 = 0.03 / 0.535 = 0.056 (5.6%)

Total: 100% (check: posteriors must sum to 1)
```

**Interpretation:**
- H1 (Payment bug): 30% → 44.9% (increased 15 pp)
- H3 (API outage): 20% → 26.2% (increased 6 pp)
- H2 (DB timeout): 25% → 14.0% (decreased 11 pp)
- H4 (DDoS): 10% → 9.3% (barely changed)

**Decision**: Investigate H1 (payment bug) first, then H3 (API outage) as backup.

---

## Sequential Evidence Updates

### Problem: Multiple Pieces of Evidence Over Time

Evidence comes in stages, need to update belief sequentially.

**Example:**
- Evidence 1: "500 errors on payment endpoint" (t=0)
- Evidence 2: "External API status page shows outage" (t+5 min)
- Evidence 3: "Our other services using same API also failing" (t+10 min)

### Approach: Chain Updates (Prior → E1 → E2 → E3)

**Step 1: Update with E1** (as above)
```
Prior → P(H|E1)
P(H1|E1) = 44.9% (payment bug)
P(H3|E1) = 26.2% (API outage)
```

**Steps 2–3: Retain every hypothesis and use conditional likelihoods**

For each new evidence item, normalize over the full hypothesis partition. Do not silently drop H2/H4/H5. The following additional likelihoods are synthetic assumptions conditioned on the evidence already seen, so shared incident information is not counted as if it were independent.

| Hypothesis | Original prior | After E1 | P(E2 given E1,H) | After E2 | P(E3 given E1,E2,H) | After E3 |
|---|---|---|---|---|---|---|
| H1: Payment bug | 30.0% | 44.86% | 0.20 | 23.97% | 0.10 | 3.40% |
| H2: DB timeout | 25.0% | 14.02% | 0.15 | 5.62% | 0.30 | 2.39% |
| H3: API outage | 20.0% | 26.17% | 0.95 | 66.42% | 0.99 | 93.19% |
| H4: DDoS | 10.0% | 9.35% | 0.10 | 2.50% | 0.20 | 0.71% |
| H5: Other | 15.0% | 5.61% | 0.10 | 1.50% | 0.15 | 0.32% |

E2 normalizer = Σᵢ P(E2|E1,Hᵢ)P(Hᵢ|E1) = 0.374299.
E3 normalizer = Σᵢ P(E3|E1,E2,Hᵢ)P(Hᵢ|E1,E2) = 0.705593.
For each stage, posteriorᵢ = conditional likelihoodᵢ × previous posteriorᵢ / normalizer.
Calculate with full precision; displayed percentages are rounded. Every posterior vector sums to 1 before rounding.

Under these assumptions H3 ends at 93.19%. This is a result of the stated model, not a verified incident diagnosis. If likelihoods for a remaining hypothesis are missing, stop for inputs or show labeled sensitivity cases; never discard its probability mass to force a result.

---

## Handling Dependent Evidence

### Problem: Evidence Items Not Independent

**Naive approach fails when**:
- E1 and E2 are correlated (not independent)
- Updating twice with same information

**Example of dependent evidence:**
- E1: "User reports payment failing"
- E2: "Another user reports payment failing"

Reports from the same incident may share information. Model their dependence; shared provenance alone does not establish the exact conditional dependence or justify discarding all repeated measurements.

### Solution 1: Treat as Single Evidence

If evidence is dependent, combine into one update:

**Instead of:**
- Update with E1: "User reports payment failing"
- Update with E2: "Another user reports payment failing"

**Do:**
- Single update with E: "Multiple users report payment failing"

Likelihood:
- P(E|Bug) = 0.90 (if bug exists, multiple users affected)
- P(E|No bug) = 0.05 (false reports rare)

### Solution 2: Conditional Likelihoods

If evidence is conditionally dependent (E2 depends on E1), use:

```
P(H|E1,E2) ∝ P(E2|E1,H) × P(E1|H) × P(H)
```

Not:
```
P(H|E1,E2) ∝ P(E2|H) × P(E1|H) × P(H)  ← Valid only if E1 and E2 are conditionally independent given H
```

**Example:**
- E1: "Test fails on staging"
- E2: "Test fails on production" (same test, likely same cause)

Conditional:
- P(E2|E1, Bug) = 0.95 (if staging failed due to bug, production likely fails too)
- P(E2|E1, Env) = 0.20 (if staging failed due to environment, production different environment)

### Red Flags for Dependent Evidence

Watch out for:
- Multiple reports of one incident (check conditional dependence or model the joint report event)
- Cascading failures (downstream failure caused by upstream)
- Repeated measurements (may add information, but shared errors/dependence must be modeled)
- Evidence from same source (correlated errors)

**Principle**: Use P(E2|E1,H) and P(E2|E1,¬H). If E2 is fully determined by already-observed E1 under every remaining hypothesis, it contributes no additional update. Marginal correlation alone is not the criterion for multiplying likelihoods.

---

## Calibration Techniques

### Problem: Over/Underconfidence Bias

Common patterns:
- **Overconfidence**: Stating 90% when true rate is 70%
- **Underconfidence**: Stating 60% when true rate is 80%

### Calibration Check: Track Predictions Over Time

**Method**:
1. Make many probabilistic forecasts (P=70%, P=40%, etc.)
2. Track outcomes
3. Group by confidence level
4. Compare stated probability to actual frequency

**Calibration record:** for each bin, report its mean forecast probability, number of resolved events, number that occurred, observed event frequency and sampling uncertainty. Count event occurrence, not whether a hard yes/no classification was correct. Broad probability ranges without their mean are insufficient for precise comparisons; sparse or dependent samples limit conclusions.

### Calibration Curve

Plot mean stated probability on the x-axis and observed event frequency on the y-axis. The diagonal represents agreement in the population. Above it, the event occurred more often than predicted (underprediction); below it, less often (overprediction). A finite sample does not establish perfect calibration.

### Debiasing Techniques

**For overconfidence:**
- Consider alternative explanations (how could I be wrong?)
- Base rate check (what's the typical success rate?)
- Pre-mortem: "It's 6 months from now and we failed. Why?"
- Distinguish sensitivity ranges from confidence/credible/prediction intervals; supply a method before assigning interval coverage

**For underconfidence:**
- Review past successes (build evidence for confidence)
- Test predictions: Am I systematically too cautious?
- Cost of inaction: What's the cost of waiting for certainty?

### Brier Score (Overall Probability Forecast Score)

For resolved binary events, Brier = mean((pᵢ − yᵢ)²), where yᵢ is 1 when the defined event occurred and 0 otherwise. For (0.8,1), (0.6,0), (0.9,1), the score is (0.04 + 0.36 + 0.01)/3 = 0.1367.

Zero means every forecast was exactly correct at probability 0 or 1; it is stronger than calibration alone. Predicting 0.5 for every event scores 0.25, while a constant 0.1 forecast with a 10% event rate has expected score 0.09. Scores depend on the event mix: compare with an appropriate baseline on the same cases, not a universal expert-score cutoff. Brier combines calibration, discrimination and outcome uncertainty; a lower score alone does not prove better calibration. See the [probability calibration reference](https://scikit-learn.org/stable/modules/calibration.html).

---

## Advanced Applications

### Application 1: Hierarchical Priors

When you're uncertain about the prior itself.

**Example:**
- Question: "Will project finish on time?"
- Uncertain about base rate: "Do similar projects finish on time 30% or 60% of the time?"

**Approach**: Model uncertainty in prior

```
P(On time) = Weighted average of different base rates

Scenario 1: Base rate = 30% (if similar to past failures), Weight = 40%
Scenario 2: Base rate = 50% (if average project), Weight = 30%
Scenario 3: Base rate = 70% (if similar to past successes), Weight = 30%

Prior P(On time) = (0.30 × 0.40) + (0.50 × 0.30) + (0.70 × 0.30)
                  = 0.12 + 0.15 + 0.21
                  = 0.48 (48%)
```

Then update this 48% prior with evidence.

### Application 2: Bayesian Model Comparison

Compare which model/theory better explains data.

**Example:**
- Model A: "Bug in feature X"
- Model B: "Infrastructure issue"

Evidence: 10 data points

```
P(Model A|Data) / P(Model B|Data) = [P(Data|Model A) × P(Model A)] / [P(Data|Model B) × P(Model B)]
```

**Bayes Factor** = P(Data|Model A) / P(Data|Model B)

- BF > 10: Strong evidence for Model A
- BF = 3-10: Moderate evidence for Model A
- BF = 1: Equal evidence
- BF < 0.33: Evidence against Model A

### Application 3: Forecasting with Bayesian Updates

Use for repeated forecasting (elections, product launches, project timelines).

**Process:**
1. Start with base rate prior
2. Update weekly as new evidence arrives
3. Track belief evolution over time
4. Compare final forecast to outcome (calibration check)

**Example: Product launch success**

```
Week -8: Prior = 60% (base rate for similar launches)
Week -6: Beta feedback positive → Update to 70%
Week -4: Competitor launches similar product → Update to 55%
Week -2: Pre-orders exceed target → Update to 75%
Week 0: Launch → Actual success: Yes ✓

Forecast evolution: 60% → 70% → 55% → 75% → (Outcome: Yes)
```

**Calibration**: One resolved event cannot establish calibration. Across a suitable set of forecasts near 75%, compare mean probability with event frequency and report finite-sample uncertainty; do not require exactly 7–8 successes out of ten.

---

## Quality Checklist for Complex Cases

**Multiple Hypotheses**:
- [ ] All hypotheses listed (including catch-all "Other")
- [ ] Priors sum to 1.0
- [ ] Likelihoods defined for all hypothesis-evidence pairs
- [ ] Posteriors sum to 1.0 (math check)
- [ ] Interpretation provided (which hypothesis favored? by how much?)

**Sequential Updates**:
- [ ] Evidence items clearly independent or conditional dependence noted
- [ ] Each update uses previous posterior as new prior
- [ ] Belief evolution tracked (how beliefs changed over time)
- [ ] Final conclusion integrates all evidence
- [ ] Timeline shows when each piece of evidence arrived

**Calibration**:
- [ ] Considered alternative explanations (not overconfident?)
- [ ] Checked against base rates (not ignoring priors?)
- [ ] Uncertainty is typed and its assumptions/method stated; a sensitivity range is not a confidence interval
- [ ] Identified assumptions that could make forecast wrong
- [ ] Planned follow-up to track calibration (compare forecast to outcome)

**Minimum Standard for Complex Cases**:
- Multiple hypotheses: Score ≥ 4.0 on rubric
- High-stakes forecasts: Plan validation appropriate to the event, sampling uncertainty and dependence; a fixed count such as ten does not certify calibration
