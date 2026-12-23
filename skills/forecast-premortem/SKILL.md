---
name: forecast-premortem
description: Stress-tests predictions by assuming failure and working backward to identify blind spots, tail risks, and overconfidence. Applies Gary Klein's premortem technique to probabilistic forecasting. Use when a probability is above 80% or below 20%, need to identify tail risks and unknown unknowns, want to examine unsupported certainty, or when user mentions premortem, backcasting, what could go wrong, stress test, or black swans.
---

# Forecast Pre-Mortem

## Table of Contents
- [Interactive Menu](#interactive-menu)
- [Quick Reference](#quick-reference)
- [Resource Files](#resource-files)

**Core Principle**: Invert the problem. Instead of "Will this succeed?", ask "It has failed -- why?"

---

## Interactive Menu

**What would you like to do?**

### Core Workflows

**1. [Run a Failure Premortem](#1-run-a-failure-premortem)** - Assume prediction failed, explain why
**2. [Run a Success Premortem](#2-run-a-success-premortem)** - For pessimistic predictions (<20%)
**3. [Dragonfly Eye Perspective](#3-dragonfly-eye-perspective)** - View failure through multiple lenses
**4. [Identify Tail Risks](#4-identify-tail-risks)** - Find black swans and unknown unknowns
**5. [Review Uncertainty](#5-review-uncertainty)** - Examine assumptions and supported ranges
**6. [Learn the Framework](#6-learn-the-framework)** - Deep dive into methodology
**7. Exit** - Return to main forecasting workflow

---

## 1. Run a Failure Premortem

**Let's stress-test your prediction by imagining it has failed.**

```
Failure Premortem Progress:
- [ ] Step 1: State the prediction and current confidence
- [ ] Step 2: Time travel to failure
- [ ] Step 3: Write the history of failure
- [ ] Step 4: Identify concrete failure modes
- [ ] Step 5: Assess plausibility and adjust
```

### Step 1: State the prediction and current confidence

**Tell me:**
1. What are you predicting?
2. What's your current probability?
3. What uncertainty range, if any, do you have, and how was it derived?

**Example:** "This startup will reach $10M ARR within 2 years" - Probability: 75%, sensitivity range under stated assumptions: 60-85% (illustrative, not a coverage claim)

### Step 2: Time travel to failure

**The Crystal Ball Exercise:**

For this explicitly hypothetical exercise, assume **the event did NOT happen by [resolution date]**. Keep the imagined account labeled as a scenario, not an observed result.

**How does it feel?** Use surprise to surface assumptions worth checking; it does not measure statistical calibration.

### Step 3: Write the history of failure

**Backcasting Narrative:** Starting from the failure point, work backward in time. Write the story of how we got here.

**Prompts:**
- "The headlines that led to this were..."
- "The first sign of trouble was when..."
- "In retrospect, we should have known because..."
- "The critical mistake was..."

**Frameworks to consider:**
- **Internal friction:** Team burned out, co-founders fought, execution failed
- **External shocks:** Regulation changed, competitor launched, market shifted
- **Structural flaws:** Unit economics didn't work, market too small, tech didn't scale
- **Black swans.** A surprise change that makes the project’s central assumption obsolete.

See [Failure Mode Taxonomy](resources/failure-mode-taxonomy.md) for comprehensive categories.

### Step 4: Identify concrete failure modes

**Extract specific, actionable failure causes from your narrative.**

For each failure mode: (1) What happened, (2) Why it caused failure, (3) How likely it is, (4) Early warning signals

**Example:**
| Failure Mode | Mechanism | Likelihood | Warning Signals |
|--------------|-----------|------------|-----------------|
| Key engineer quit | Lost technical leadership, delayed product | 15% | Declining code commits, complaints |
| Competitor launched free tier | Destroyed unit economics | 20% | Hiring spree, beta leaks |
| Regulation passed | Made business model illegal | 5% | Proposed legislation, lobbying |

### Step 5: Assess plausibility and adjust

**Use narrative plausibility as a diagnostic, not a numerical update.** Easy-to-imagine failures, a long list of risks or surprising scenarios identify questions to investigate. They do not justify fixed percentage-point reductions or automatic interval widening. Check sources, dependence, forecast horizon and whether the baseline already includes each risk. If no new evidence or corrected assumption supports an update, retain the estimate and report the uncertainty.

**Quantitative method: define events and account for overlap.** The narrative assumes failure for exploration; shares of causes *given failure* do not estimate the chance of failure itself. Obtain unconditional probabilities for the same forecast horizon, with evidence or explicit assumptions. A risk must actually imply the defined failure before it can enter a terminal-failure union.

- Mutually exclusive failure events: add probabilities.
- Independent failure events: `P(any) = 1 - product(1 - p_i)`.
- Dependent events: use supported conditional probabilities/overlaps. For two events, `P(A or B) = P(A) + P(B) - P(A and B)`.
- Unknown dependence: report `max(p_i) <= P(any listed failure) <= min(1, sum(p_i))`. A sum is an upper bound, not a calibrated estimate, and the list may omit other failures.

For illustration, failures with probabilities 15% and 20% and a 10% overlap imply 25% for their union, not 35%. That is consistent with a 75% success forecast if these are the exhaustive failure events. A merely listed risk already reflected in the baseline is not new evidence. Change the forecast only with a justified update; retain unresolved dependence as a limitation.

**Next:** Return to [menu](#interactive-menu) or document findings

---

## 2. Run a Success Premortem

**For pessimistic predictions - assume the unlikely success happened.**

```
Success Premortem Progress:
- [ ] Step 1: State pessimistic prediction (<20%)
- [ ] Step 2: Time travel to success
- [ ] Step 3: Write the history of success
- [ ] Step 4: Identify how you could be wrong
- [ ] Step 5: Assess and adjust upward if needed
```

### Step 1: State pessimistic prediction

**Tell me:** (1) What low-probability event are you predicting? (2) Why is your confidence so low?

**Example:** "Fusion energy will be commercialized by 2030" - Probability: 10%, Reasoning: Technical challenges too great

### Step 2: Time travel to success

**Hypothetical scenario: it is now 2030 and fusion energy is commercially available.** Assume this for exploration; do not report it as a fact.

### Step 3: Write the history of success

**Backcasting the unlikely:** What had to happen for this to occur?
- "The breakthrough came when..."
- "We were wrong about [assumption] because..."
- "The key enabler was..."
- "In retrospect, we underestimated..."

### Step 4: Identify how you could be wrong

**Challenge your pessimism:**
- Are you anchoring too heavily on current constraints?
- Are you underestimating exponential progress?
- Are you ignoring parallel approaches?
- Are you biased by past failures?

### Step 5: Assess and adjust upward if needed

A plausible success narrative identifies assumptions to test. Increase the probability only when new evidence or a justified correction supports the update; document it. Imagining the story alone is not evidence.

**Next:** Return to [menu](#interactive-menu)

---

## 3. Dragonfly Eye Perspective

**View the failure through multiple conflicting perspectives.**

The dragonfly has compound eyes that see from many angles simultaneously. We simulate this by adopting radically different viewpoints.

```
Dragonfly Eye Progress:
- [ ] Step 1: The Skeptic (why this will definitely fail)
- [ ] Step 2: The Fanatic (why failure is impossible)
- [ ] Step 3: The Disinterested Observer (neutral analysis)
- [ ] Step 4: Synthesize perspectives
- [ ] Step 5: Extract robust failure modes
```

### Step 1: The Skeptic

**Channel the harshest critic.** You are a short-seller, a competitor, a pessimist. Why will this DEFINITELY fail?

**Be extreme:** Assume worst case, highlight every flaw, no charity, no benefit of doubt

**Output:** List of failure reasons from skeptical view

### Step 2: The Fanatic

**Channel the strongest believer.** You are the founder's mother, a zealot, an optimist. Why is failure IMPOSSIBLE?

**Be extreme:** Assume best case, highlight every strength, maximum charity and optimism

**Output:** List of success reasons from optimistic view

### Step 3: The Disinterested Observer

**Channel a neutral analyst.** You have no stake in the outcome. You're running a simulation, analyzing data dispassionately.

**Be analytical:** No emotional investment, pure statistical reasoning, reference class thinking

**Output:** Balanced probability estimate with reasoning

### Step 4: Synthesize perspectives

**Find the overlap:** Which failure modes appeared in ALL THREE perspectives?
- Skeptic mentioned it
- Even fanatic couldn't dismiss it
- Observer identified it statistically

**These are cross-perspective candidates**, not independent evidence of likelihood. Retain evidence-backed risks even if a simulated advocate dismisses them.

### Step 5: Extract robust failure modes

**The synthesis:**

| Failure Mode | Skeptic | Fanatic | Observer | Robust? |
|--------------|---------|---------|----------|---------|
| Market too small | Definitely | Debatable | Base rate suggests yes | YES |
| Execution risk | Definitely | No way | 50/50 | Maybe |
| Tech won't scale | Definitely | Already solved | Unknown | Investigate |

Investigate these candidates and update only from evidence or corrected assumptions, not agreement among simulated perspectives.

**Next:** Return to [menu](#interactive-menu)

---

## 4. Identify Tail Risks

**Find the black swans and unknown unknowns.**

```
Tail Risk Identification Progress:
- [ ] Step 1: Define what counts as "tail risk"
- [ ] Step 2: Systematic enumeration
- [ ] Step 3: Impact × Probability matrix
- [ ] Step 4: Set kill criteria
- [ ] Step 5: Monitor signposts
```

### Step 1: Define what counts as "tail risk"

**Criteria:** Low probability (<5%), High impact (would completely change outcome), Outside normal planning, Often exogenous shocks

**Examples.** A new file format becomes standard overnight or a supplier unexpectedly retires the only compatible connector.

### Step 2: Systematic enumeration

**Use the PESTLE framework for comprehensive coverage:**

- **Political:** Elections, coups, policy changes, geopolitical shifts
- **Economic:** Recession, inflation, currency crisis, market crash
- **Social:** Cultural shifts, demographic changes, social movements
- **Technological:** Breakthrough inventions, disruptions, cyber attacks
- **Legal:** New regulations, lawsuits, IP challenges, compliance changes
- **Environmental.** A season shifts outside the planning window.

For each category, ask: "What low-probability event would kill this prediction?"

See [Failure Mode Taxonomy](resources/failure-mode-taxonomy.md) for detailed categories.

### Step 3: Impact × Probability matrix

**Plot your tail risks:**

```
High Impact
│
│  [New format]      [Connector retired]
│
│
│  [Recession]       [Competitor Emerges]
│
└─────────────────────────────────────→ Probability
  Low                              High
```

**Focus on:** High impact, even if very low probability

### Step 4: Set kill criteria

**For each major tail risk, define the "kill criterion":**

**Format:** "If [event X] happens, probability drops to [Y]%"

**Examples:**
- "If FDA rejects our drug, probability drops to 5%"
- "If key engineer quits, probability drops to 30%"
- "If competitor launches free tier, probability drops to 20%"
- "If regulation passes, probability drops to 0%"

**Why this matters:** You now have clear indicators to watch

### Step 5: Monitor signposts

**For each kill criterion, identify early warning signals:**

| Kill Criterion | Warning Signals | Check Frequency |
|----------------|----------------|-----------------|
| FDA rejection | Phase 2 trial results, FDA feedback | Monthly |
| Engineer quit | Code velocity, satisfaction surveys | Weekly |
| Competitor launch | Hiring spree, beta leaks, patents | Monthly |
| Regulation | Proposed bills, lobbying, hearings | Quarterly |

**Propose monitoring:** Calendar reminders, news alerts, automated tracking. Create them only with the necessary tools and authorization; otherwise return the plan without claiming setup.

**Next:** Return to [menu](#interactive-menu)

---

## 5. Review Uncertainty

1. **Identify the quantity:** Is this an event probability, an estimated parameter, or a future numeric outcome? A binary event resolves to 0 or 1; that result cannot validate a probability interval for one forecast.
2. **Name the range:** Formal confidence, credible and prediction intervals have different meanings. Supply the model/data, method and assumptions before claiming a coverage level. Otherwise use a clearly labeled sensitivity range or say the range is unavailable.
3. **Trace the premortem findings:** List newly evidenced failure modes and corrected assumptions. Preserve the current estimate when the exercise only produced imaginable stories. Do not apply a score-to-width multiplier or arbitrary 15–30% adjustment.
4. **Recompute under stated assumptions:** For sensitivity analysis, show which assumption produces each endpoint; probability endpoints must be within 0–100%. For a formal interval, rerun its specified method. Do not invent or mechanically widen bounds.
5. **Document limits and next evidence:** Record the prior and revised estimate/range, why it changed (or did not), unresolved overlap, and monitoring plan. Assess calibration later using a suitable set of resolved forecasts.

**Next:** Return to [menu](#interactive-menu)

---

## 6. Learn the Framework

**Deep dive into the methodology.**

### Resource Files

📄 **[Premortem Principles](resources/premortem-principles.md)** - Why humans are overconfident, hindsight bias and outcome bias, the power of inversion, research on premortem effectiveness

📄 **[Backcasting Method](resources/backcasting-method.md)** - Structured backcasting process, temporal reasoning techniques, causal chain construction, narrative vs quantitative backcasting

📄 **[Failure Mode Taxonomy](resources/failure-mode-taxonomy.md)** - Comprehensive failure categories, internal vs external failures, preventable vs unpreventable, PESTLE framework for tail risks, kill criteria templates

**Next:** Return to [menu](#interactive-menu)

---

## Quick Reference

### The Premortem Commandments

1. **Assume failure within the exercise** - Label the narrative hypothetical
2. **Be specific** - Vague risks don't help; concrete mechanisms do
3. **Use multiple perspectives** - Skeptic, fanatic, observer
4. **Quantify failure modes** - Estimate probability of each
5. **Set kill criteria** - Know what would change your mind
6. **Monitor signposts** - Track early warning signals
7. **Use supported uncertainty ranges** - Storytelling ease does not measure coverage

### One-Sentence Summary

> Assume your prediction has failed, write the history of how, and use that to identify blind spots and adjust confidence.

### Integration with Other Skills

- **Before:** Use after inside view analysis (you need something to stress-test)
- **After:** Use `scout-mindset-bias-check` to validate adjustments
- **Companion:** Works with `bayesian-reasoning-calibration` for quantitative updates
- **Feeds into:** Monitoring systems and adaptive forecasting

---

## Resource Files

📁 **resources/**
- [premortem-principles.md](resources/premortem-principles.md) - Theory and research
- [backcasting-method.md](resources/backcasting-method.md) - Temporal reasoning process
- [failure-mode-taxonomy.md](resources/failure-mode-taxonomy.md) - Comprehensive failure categories

---

**Ready to start? Choose a number from the [menu](#interactive-menu) above.**
