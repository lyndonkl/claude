# Project Risk Management: Advanced Methodologies

## Table of Contents
1. [Quantitative Risk Analysis](#1-quantitative-risk-analysis)
2. [Risk Aggregation and Portfolio View](#2-risk-aggregation-and-portfolio-view)
3. [Advanced Probability Estimation](#3-advanced-probability-estimation)
4. [Decision Trees and Sequential Risks](#4-decision-trees-and-sequential-risks)
5. [Earned Value Management for Risk](#5-earned-value-management-for-risk)
6. [Organizational Risk Maturity](#6-organizational-risk-maturity)

---

## 1. Quantitative Risk Analysis

### Monte Carlo Simulation

**When to use**: Estimate project timeline/budget uncertainty by simulating thousands of scenarios

**Process**:
1. For each task, estimate optimistic/most likely/pessimistic duration (PERT: (O + 4M + P) / 6)
2. Define probability distributions (triangular, normal, log-normal)
3. Run 10,000+ simulations randomizing task durations
4. Analyze simulated completion-time percentiles P50/P80/P95. These are conditional on the inputs/model, not confidence intervals for an estimated mean. Respect task dependencies and critical-path structure when combining durations.

**Example - 3-month project with uncertainty**:
- Deterministic estimate (ignoring risk): 90 days
- P50 (median, 50% confidence): 95 days (5 days buffer)
- P80 (80% confidence): 110 days (20 days buffer)
- P95 (95% confidence): 125 days (35 days buffer)

**Interpretation**: P50 = 95 implies at least half the modeled completion times exceed 90 days; the exact miss probability at 90 requires the simulated CDF. P80 = 110 gives an illustrative 80th-percentile completion target 20 days above the 90-day baseline. These example percentiles are hypothetical, not a reported simulation.

**Tools**: @RISK (Excel add-in), Crystal Ball, Python (numpy.random), R

### Three-Point Estimation (PERT)

**Formula**: Expected Duration = (Optimistic + 4×Most Likely + Pessimistic) / 6

**Example**:
- Task: Database migration
- Optimistic bound: 3 days
- Most likely duration (mode): 7 days
- Pessimistic bound: 15 days
- **PERT Estimate**: (3 + 4×7 + 15) / 6 = **7.67 days**
- **Heuristic Standard Deviation**: (15 - 3) / 6 = **2 days**
- **Illustrative normal approximation for the central 80% duration range**: 7.67±1.28×2 = **5.11 to 10.23 days**. This is not a confidence interval or an exact beta-PERT quantile; use an explicit distribution/simulation if tail probabilities matter.

**Advantages**: Accounts for uncertainty, easy to elicit from experts
**Disadvantages**: Sensitive to elicited bounds/mode and the chosen distribution; beta-PERT need not be symmetric, and the simple standard-deviation rule is an approximation.

### Sensitivity Analysis

**Purpose**: Identify which risks have biggest impact on outcomes (tornado diagram)

**Process**:
1. Baseline scenario: Most likely value for all variables
2. Vary each variable one at a time from low to high
3. Measure impact on outcome (e.g., total project cost)
4. Rank variables by impact range (tornado shape)

**Example - Project cost sensitivity**:
| Variable | Low | High | Impact Range |
|----------|-----|------|--------------|
| Labor rate | -$50K | +$80K | **$130K** (biggest impact) |
| Equipment cost | -$30K | +$40K | **$70K** |
| Timeline delay | -$10K | +$25K | **$35K** (smallest impact) |

**Insight**: Focus mitigation on labor rate (biggest leverage), less on timeline

---

## 2. Risk Aggregation and Portfolio View

### Risk Correlation

**Problem**: In general P(A and B)=P(A)×P(B|A). Independence permits multiplying marginals; positive or negative dependence can raise or lower joint probability.

**Example**:
- Risk A: Vendor 1 delays (Prob=30%)
- Risk B: Vendor 2 delays (Prob=30%)
- **If independent**: P(both delay) = 0.3 × 0.3 = **9%**
- **Illustrative positive dependence** (shared shortage): an assumed P(both delay)=25% is consistent with 30% marginals, but requires evidence; it cannot exceed 30% with these marginals.

**Mitigation**: Identify correlated risks (shared root causes: economy, weather, supply chain), don't assume independence

### Expected Monetary Value (EMV)

**Formula**: EMV=Σ(probability×incremental monetary payoff), using actual probabilities in [0,1], a common period/currency, and nonduplicated additive consequences. Linearity does not require independence; interactions or overlapping losses require a joint scenario model. Ordinal 1–5 matrix scores are not probabilities.

**Example - 3 risks**:
| Risk | Prob | Impact | EMV |
|------|------|--------|-----|
| Vendor delay | 40% | -$100K | **-$40K** |
| Quality issue | 20% | -$50K | **-$10K** |
| Early completion (opportunity) | 30% | +$30K | **+$9K** |
| **Total EMV** | | | **-$41K** |

**Interpretation**: Expected incremental payoff is −$41K. A $50K reserve would be a separate planning choice, not a percentile guarantee derived from this mean. Choose reserves using risk tolerance and the modeled loss distribution; opportunities do not guarantee cash for downside events.

**Use case**: Prioritize mitigation by EMV (biggest expected loss first), size contingency reserves

### Risk Burn-Down Chart

**Purpose**: Track risk evolution over project lifecycle (like sprint burn-down)

**Metrics**:
- Ordinal score trend (a prioritization index, not monetary exposure), kept separate from monetary EMV/loss-distribution measures
- Number of open risks by priority (Critical/High/Medium/Low)
- Risk velocity (new risks - closed risks per week)

**Healthy pattern**:
- Risk exposure decreases over time (mitigation working)
- Critical/High risks trend to zero (resolved or mitigated to Medium/Low)
- Risk velocity neutral or negative (closing faster than opening)

**Red flag pattern**:
- Risk exposure increasing (mitigation not working, new issues emerging)
- Critical/High risks increasing (problems escalating)
- Risk velocity positive (opening faster than closing → overwhelmed)

---

## 3. Advanced Probability Estimation

### Base Rate Neglect (Avoid Overconfidence)

**Problem**: People ignore historical frequencies, overestimate unique circumstances

**Example**:
- Question: "What's probability our migration succeeds on time?"
- Naive answer: "We're confident, 90%" (overconfident, ignores history)
- **Base rate check**: "What % of similar migrations succeed on time historically?"
  - Industry data: 40% of migrations hit deadline
  - Our company: 3 of last 5 migrations were late (60% late)
- **Starting estimate**: Both illustrated sources imply 40% on-time completion (3 of 5 late means 2 of 5 on time). The five-project sample is highly uncertain; document any evidence-based adjustment instead of inventing a 40–60% base-rate range.

**Process**:
1. Find reference class (similar past projects)
2. Calculate base rate (how often did X happen?)
3. Adjust for unique factors (better team? More complexity?)
4. Avoid overweighting unique factors (regression to mean)

### Calibration Training

**Goal**: Improve probability estimates by testing against reality

**Exercise**:
1. Make 20 predictions with prediction intervals (e.g., "Project will take 30-50 days, 80% confident")
2. Track outcomes (how many fell within your interval?)
3. **Coverage check**: Under calibrated 80% intervals, the expected covered count is 16 of 20, not a requirement to observe exactly 16. Report the observed count and finite-sample uncertainty; dependence between cases can further reduce the information.
4. **Potential overconfidence**: Observing 10 of 20 covered is evidence to investigate, not an automatic diagnosis; check case selection, interval method, dependence and sample uncertainty.

**Debiasing**:
- If repeated, relevant coverage checks support undercoverage: investigate the model and revise interval construction; do not merely widen until a small sample hits a quota.
- If checks support overcoverage: examine whether intervals can be sharpened without losing the target coverage on new cases.
- Repeat calibration exercises quarterly to maintain skills

### Decomposition for Probability

**Problem**: Hard to estimate "What's probability of successful launch?"
**Solution**: Break into sub-components with clearer probabilities

**Illustrative conditional chain** (events T = tech ready, M = demand, C = no competitor first, O = ops ready):
- P(T)=80%
- P(M|T)=60%
- P(C|T,M)=70%
- P(O|T,M,C)=90%
- P(T,M,C,O)=0.8×0.6×0.7×0.9=**30.24%**

These are assumed conditional estimates for illustration, not empirical estimates inferred from interview intent. Marginal probabilities cannot be substituted without justified independence. If conditional/joint estimates are unavailable, report the combined probability as unassessed or show explicit dependency scenarios. Prioritize mitigation by achievable change, consequences and cost, not the smallest factor alone.

---

## 4. Decision Trees and Sequential Risks

### When Risks Have Dependencies

**Example - Sequential decisions**:
```
                        ┌─ Prototype succeeds (60%) ─> Build (cost: $200K) ─┐
Start ($50K) ─> Prototype                                                    ├─> Success ($1M value)
                        └─ Prototype fails (40%) ─> Stop (cost: $50K)       ┘
```

**Expected Value**:
- EV(Prototype) = 0.6 × ($1M - $200K - $50K) + 0.4 × (-$50K) = **$430K**
- Decision: Prototype (EV = $430K) vs Don't Start (EV = $0) → **Prototype wins**

**Fold-back method**:
1. Start at end nodes (outcomes)
2. At chance nodes, take a conditional-probability-weighted average of net outcomes; at decision nodes, choose the maximum feasible value. Charge each cost once.
3. Choose branch with highest EV at each decision

**Value of information** (same 60%/40% states):
- Assume a perfect signal can replace the $50K prototype and reveals whether the $200K build will deliver $1M; the signal does not make success certain.
- Gross value with perfect information=0.6×($1M−$200K)+0.4×$0=**$480K** (build only in the favorable state).
- EVPI=$480K−$430K=**$50K** maximum total signal price under these assumptions.
- With a $20K signal fee, value = $460K and net improvement over the prototype policy = $30K.
- If the signal cannot replace the prototype, or has errors, rebuild the decision tree; do not reuse this value.

---

## 5. Earned Value Management for Risk

### Integrating Risks into EVM

**Standard EVM**:
- Planned Value (PV): Budget for work scheduled
- Earned Value (EV): Budget for work completed
- Actual Cost (AC): Actual spend
- Schedule Variance (SV) = EV - PV (negative = behind schedule)
- Cost Variance (CV) = EV - AC (negative = over budget)

**Risk-Adjusted EVM**:
- **Budget At Completion (BAC)**: $500K baseline
- **Risk Reserve**: $50K (a separately justified planning allowance, not a percentile or reserve derived from EMV alone)
- **Total Budget**: $550K (BAC + Reserve)
- **Risk Burn Rate**: How fast are risks being retired vs reserve consumed?

**Metrics**:
- **Illustrative cost forecast**: BAC + remaining expected incremental loss (positive cost sign) + overruns not already included in BAC/remaining losses. Document overlap and opportunity treatment; do not add the negative signed payoff EMV above as though it were a positive cost.
- **Contingency Draw-Down**: % of risk reserve consumed vs % of project complete
  - Healthy: 30% reserve used, 40% project complete (consuming slower than progress)
  - Unhealthy: 60% reserve used, 30% project complete (consuming faster → may exhaust reserve)

---

## 6. Organizational Risk Maturity

### Risk Maturity Levels

**Level 1 - Ad Hoc**: No structured risk management, reactive only
- Indicators: Risks discovered after they occur, no register, fire-fighting culture
- Impact: High surprise rate, frequent crises, low stakeholder confidence

**Level 2 - Initial**: Basic risk register exists, sporadic updates
- Indicators: Kickoff risk workshop, register created but rarely reviewed, no mitigation tracking
- Impact: Some visibility, but stale data leads to false confidence

**Level 3 - Managed**: Regular risk reviews, mitigation tracked, integrated into planning
- Indicators: Weekly/monthly reviews, risk owners accountable, mitigation in project plan
- Impact: Fewer surprises, proactive culture, stakeholder confidence improving

**Level 4 - Measured**: Quantitative risk analysis, historical data tracked, continuous improvement
- Indicators: Monte Carlo simulation, calibration against actuals, lessons learned database
- Impact: Accurate forecasting, data-driven decisions, high stakeholder confidence

**Level 5 - Optimizing**: Risk management embedded in culture, predictive analytics, portfolio optimization
- Indicators: Cross-project risk aggregation, predictive models, automated monitoring
- Impact: Strategic advantage from risk management, industry-leading performance

### Building Risk Culture

**Key behaviors**:
- **Blameless**: Focus on system fixes, not individual fault (see postmortem skill)
- **Proactive**: Reward early risk identification, not just mitigation
- **Transparent**: Make risks visible (dashboards, reviews), don't hide bad news
- **Data-driven**: Track actual vs estimated probability/impact, improve calibration
- **Integrated**: Risk discussions in every planning meeting, not separate silo

**Anti-patterns**:
- ❌ Shoot the messenger (punishing bad news → risks hidden until crisis)
- ❌ Risk theater (create register for compliance, never use it)
- ❌ Optimism bias (always underestimate risks, "this time is different")
- ❌ Analysis paralysis (spend months on risk analysis, never mitigate)
- ❌ Siloed risks (project risks tracked separately from portfolio/strategic)

### Lessons Learned Database

**Structure**:
- Risk: [Description of risk that materialized]
- Project: [Which project]
- Impact: [Actual impact realized]
- Root Cause: [Why occurred despite mitigation]
- What Worked: [Effective mitigations/contingencies]
- What Didn't: [Ineffective actions]
- Recommendation: [How to handle in future]

**Usage**:
- Reference during risk identification (what risks hit similar projects?)
- Calibrate probability estimates (how often does X actually happen?)
- Improve mitigation effectiveness (what worked last time?)
- Onboard new PMs (learn from history without repeating mistakes)

**Metrics**:
- **Risk reoccurrence rate**: Are same risks hitting multiple projects? (need systemic fix)
- **Mitigation effectiveness**: % of mitigated risks that still occurred (need better techniques)
- **Surprise rate**: % of project issues NOT in risk register (need better identification)
- **Forecast accuracy**: Actual vs estimated P/I for materialized risks (calibration quality)
