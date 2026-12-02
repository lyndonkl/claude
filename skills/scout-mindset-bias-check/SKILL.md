---
name: scout-mindset-bias-check
description: Examines potential cognitive biases in reasoning using Julia Galef's Scout Mindset framework. Provides reversal tests, scope sensitivity checks, status quo bias tests, confidence interval audits, and full bias audits. Use when a prediction feels emotional, stuck at 50/50, or when validating forecasting process. Use when user mentions scout mindset, soldier mindset, bias check, reversal test, scope sensitivity, or cognitive distortions.
---

# Scout Mindset & Bias Check

## Table of Contents
- [Interactive Menu](#interactive-menu)
- [Quick Reference](#quick-reference)
- [Resource Files](#resource-files)

**Required context:** Record the event, horizon/resolution rule, current estimate and its evidence/model. For an interval audit, also record the quantity, interval type and method. Return missing evidence or an unassessed result explicitly; a bias checklist is a diagnostic aid, not proof of bias or a numerical correction formula.

**Core Principle:** Map the territory accurately rather than defending a position. Forecasting requires intellectual honesty -- biases systematically distort probabilities, emotional attachment clouds judgment, and motivated reasoning leads to overconfidence.

---

## Interactive Menu

**What would you like to do?**

### Core Workflows

**1. [Run the Reversal Test](#1-run-the-reversal-test)** - Check if you'd accept opposite evidence
- Detect motivated reasoning
- Validate evidence standards
- Expose special pleading

**2. [Check Scope Sensitivity](#2-check-scope-sensitivity)** - Check model-supported responses to scale
- Model-based sensitivity test
- Reference point calibration
- Magnitude assessment

**3. [Test Status Quo Bias](#3-test-status-quo-bias)** - Challenge "no change" assumptions
- Evidence for stability versus change
- Change vs stability energy
- Default state inversion

**4. [Audit Confidence Intervals](#4-audit-confidence-intervals)** - Validate CI width
- Stated interval method and assumptions
- Historical calibration
- Overconfidence check

**5. [Run Full Bias Audit](#5-run-full-bias-audit)** - Comprehensive bias scan
- All major cognitive biases
- Systematic checklist
- Prioritized remediation

**6. [Learn the Framework](#6-learn-the-framework)** - Deep dive into methodology
- Read [Scout vs Soldier Mindset](resources/scout-vs-soldier.md)
- Read [Cognitive Bias Catalog](resources/cognitive-bias-catalog.md)
- Read [Debiasing Techniques](resources/debiasing-techniques.md)

**7. Exit** - Return to main forecasting workflow

---

## 1. Run the Reversal Test

**Check if you'd accept evidence pointing the opposite direction.**

```
Reversal Test Progress:
- [ ] Step 1: State your current conclusion
- [ ] Step 2: Identify supporting evidence
- [ ] Step 3: Reverse the evidence
- [ ] Step 4: Ask "Would I still accept it?"
- [ ] Step 5: Adjust for double standards
```

### Step 1: State your current conclusion

**What are you predicting?**
- Prediction: [Event]
- Probability: [X]%
- Direction: [High/Low confidence]

### Step 2: Identify supporting evidence

**List the evidence that supports your conclusion.**

**Example:** Candidate A will win (75%)
1. Polls show A ahead by 5%
2. A has more campaign funding
3. Expert pundits favor A
4. A has better debate ratings

### Step 3: Reverse the evidence

**Imagine the same evidence pointed the OTHER way.**

**Reversed:** What if polls showed B ahead, B had more funding, experts favored B, and B had better ratings?

### Step 4: Ask "Would I still accept it?"

**The Critical Question:**
> If this reversed evidence existed, would I accept it as valid and change my prediction?

**Three possible answers:**

**A) YES - I would accept reversed evidence**
✓ No bias detected, continue with current reasoning

**B) NO - I would dismiss reversed evidence**
⚠ **Warning:** Motivated reasoning - you're accepting evidence when it supports you, dismissing equivalent evidence when it doesn't (special pleading)

**C) UNSURE - I'd need to think about it**
⚠ **Warning:** Asymmetric evidence standards suggest rationalizing, not reasoning

### Step 5: Adjust for double standards

**If you answered B or C:**

**Ask:** Why do I dismiss this evidence in one direction but accept it in the other? Is there an objective reason, or am I motivated by preference?

**Common rationalizations:**
- "This source is biased" (only when it disagrees)
- "Sample size too small" (only for unfavorable polls)
- "Outlier data" (only for data you dislike)
- "Context matters" (invoked selectively)

**The Fix:**
- **Option 1:** Reject the evidence entirely (if you wouldn't trust it reversed, don't trust it now)
- **Option 2:** Accept it in both directions (trust evidence regardless of direction)
- **Option 3:** Weight it appropriately (maybe it's weak evidence both ways)

**Probability update:** Reassess the affected evidence using consistent standards, then rerun the stated model/update. Explain any changed assumption and resulting probability. Do not shrink toward 50% by a fixed amount; if the exercise reveals no new evidence or justified correction, retain the estimate and report unresolved concerns.

**Next:** Return to [menu](#interactive-menu)

---

## 2. Check Scope Sensitivity

**Ensure your probabilities scale appropriately with magnitude.**

```
Scope Sensitivity Progress:
- [ ] Step 1: Identify the variable scale
- [ ] Step 2: Test model-based sensitivity
- [ ] Step 3: Check reference point calibration
- [ ] Step 4: Validate magnitude assessment
- [ ] Step 5: Adjust for scope insensitivity
```

### Step 1: Identify the variable scale

**What dimension has magnitude?**
- Number of people (100 vs 10,000 vs 1,000,000)
- Dollar amounts ($1K vs $100K vs $10M)
- Time duration (1 month vs 1 year vs 10 years)

### Step 2: Test model-based sensitivity

Change one input while keeping the event and other assumptions fixed. State the expected direction and magnitude from the model; probabilities need not scale linearly or change substantially. Saturation, thresholds and irrelevant inputs can justify little change.

**Example: Startup funding**
- If raised $1M: ___%
- If raised $10M: ___%
- If raised $100M: ___%

**Scope sensitivity check:** Can the model/evidence explain the response? Little change is not itself evidence of bias.

### Step 3: Check reference point calibration

**The Anchoring Test:** Did you start with a number (base rate, someone else's forecast, round number) and insufficiently adjust?

**The fix:**
- Generate probability from scratch without looking at others
- Then compare and reconcile differences
- Don't just "split the difference" - reason about why estimates differ

### Step 4: Validate magnitude assessment

**The "1 vs 10 vs 100" Test:** For your forecast, vary the scale by 10×.

**Example: Project timeline**
- 1 month: P(success) = ___%
- 10 months: P(success) = ___%
- 100 months: P(success) = ___%

**Expected:** For the cumulative event “completed by the deadline,” extending the deadline cannot lower its probability under an otherwise fixed model. The magnitude depends on the completion-time distribution; similar estimates can be justified. Do not impose a 10-point minimum change.

### Step 5: Adjust for scope insensitivity

**The problem:** Your emotional system responds to the category, not the magnitude.

**The fix:**

**Method 1: Logarithmic scaling** - Use log scale for intuition

**Method 2: Reference class by scale** - Compare compatible, sourced cohorts and horizons. A larger funding amount may correlate with prior selection/success; it does not by itself establish a causal probability increase.

**Method 3: Explicit model** - Use a fitted or otherwise justified model with probabilities in [0,1], compatible units and documented validation. Do not invent a coefficient or use an unbounded log-additive probability formula.

**Next:** Return to [menu](#interactive-menu)

---

## 3. Test Status Quo Bias

**Challenge the assumption that "no change" is the default.**

```
Status Quo Bias Progress:
- [ ] Step 1: Identify status quo prediction
- [ ] Step 2: Identify mechanisms sustaining status quo
- [ ] Step 3: Invert the default
- [ ] Step 4: Check evidence for change and persistence
- [ ] Step 5: Adjust probabilities
```

### Step 1: Identify status quo prediction

**Are you predicting "no change"?** Examples: "This trend will continue," "Market share will stay the same," "Policy won't change"

Status quo predictions often get inflated probabilities because change feels risky.

### Step 2: Identify mechanisms sustaining status quo

List the incentives, constraints, maintenance and past transition rates that support either persistence or change. Treat an “energy to maintain” analogy as a prompt for investigation, not a physical law that sets probabilities for social systems. Use a relevant reference class and explicit horizon.

### Step 3: Invert the default

**Mental Exercise:**
- **Normal framing:** "Will X change?" (Default = no)
- **Inverted framing:** "Will X stay the same?" (Default = no)

**Coherence check:** If change and no change are exhaustive complements for the same event/horizon, their probabilities sum to 100%. A mismatch flags inconsistent event definitions or estimates; it does not diagnose its cause as status quo bias.

### Step 4: Check evidence for change and persistence

Test the proposed mechanism against observations. Maintenance effort can explain persistence as well as fragility; neither direction follows automatically. Avoid importing the second law of thermodynamics as a probability model for markets or policy.

### Step 5: Update only from supported corrections

Document any mistaken assumption or newly evidenced transition mechanism, and rerun the model or evidence update. Preserve the forecast if no justified numerical update is available. Do not subtract a fixed 10–20% from status quo merely because maintaining it requires effort.

**Next:** Return to [menu](#interactive-menu)

---

## 4. Audit Confidence Intervals

**Check what a range measures and whether its claimed coverage is supported.**

1. **Identify the quantity and range type.** Separate an event probability, an estimated parameter, and a future numeric outcome. Name a frequentist confidence interval, Bayesian credible interval, prediction interval, or noncoverage sensitivity range; record data, method and assumptions. If these are absent, return the range as unvalidated or unavailable.
2. **Inspect assumptions.** Surprise can reveal assumptions to investigate; it cannot establish coverage. A binary event resolves to 0 or 1, which does not test an interval around that event's estimated probability.
3. **Evaluate the appropriate history.** For binary forecasts, compare probability buckets with outcome frequencies across a suitable resolved set and report sample sizes/uncertainty. For numeric prediction intervals, evaluate out-of-sample outcome coverage. Confidence-interval coverage concerns the repeated-sampling procedure for its target parameter; do not substitute observed outcomes for that parameter.
4. **Check the model's uncertainty calculation.** Outcome spread, uncertainty of an estimated mean, and uncertainty about a probability differ. For example, with known population SD σ, the standard error of a sample mean is σ/√n under the relevant sampling assumptions; the interval is not simply the reference-class SD.
5. **Recompute and record.** Correct the identified model/data issue and rerun its interval method. Validate calibration adjustments on held-out or later outcomes. Do not multiply widths by arbitrary factors or infer 80% coverage from user agreement. For unsupported models, report sensitivity to explicit assumptions without a formal coverage claim.

**Return:** prior and revised estimate/range (or unchanged/unavailable), type/method, evidence for each change, and unresolved gaps.

**Next:** Return to [menu](#interactive-menu)

---

## 5. Run Full Bias Audit

**Comprehensive scan of major cognitive biases.**

```
Full Bias Audit Progress:
- [ ] Step 1: Confirmation bias check
- [ ] Step 2: Availability bias check
- [ ] Step 3: Anchoring bias check
- [ ] Step 4: Affect heuristic check
- [ ] Step 5: Overconfidence check
- [ ] Step 6: Attribution error check
- [ ] Step 7: Prioritize and remediate
```

See [Cognitive Bias Catalog](resources/cognitive-bias-catalog.md) for detailed descriptions.

**Quick audit questions:**

### 1. Confirmation Bias
- [ ] Did I seek out disconfirming evidence?
- [ ] Did I give equal weight to evidence against my position?
- [ ] Did I actively try to prove myself wrong?

**If NO to any → Investigate possible confirmation bias; this checklist does not establish it.**

### 2. Availability Bias
- [ ] Did I check whether recent/memorable examples are representative?
- [ ] Did I use systematic data vs "what comes to mind"?
- [ ] Did I check if my examples are representative?

**If NO to any → Investigate possible availability bias; this checklist does not establish it.**

### 3. Anchoring Bias
- [ ] Did I generate my estimate independently first?
- [ ] Did I avoid being influenced by others' numbers?
- [ ] Did I adjust sufficiently from initial anchor?

**If NO to any → Investigate possible anchoring bias; this checklist does not establish it.**

### 4. Affect Heuristic
- [ ] Did I identify any emotional preference for the outcome?
- [ ] Did I separate "what I want" from "what will happen"?
- [ ] Would I make the same forecast if incentives were reversed?

**If NO to any → Investigate possible affect heuristic; this checklist does not establish it.**

### 5. Overconfidence
- [ ] Did I run a premortem?
- [ ] Is my uncertainty range typed and supported by its method?
- [ ] Did I identify ways I could be wrong?

**If NO to any → Investigate possible overconfidence; this checklist does not establish it.**

### 6. Fundamental Attribution Error
- [ ] Did I attribute success to skill vs luck appropriately?
- [ ] Did I consider situational factors, not just personal traits?
- [ ] Did I avoid "great man" narratives?

**If NO to any → Investigate possible attribution error; this checklist does not establish it.**

### Step 7: Prioritize and remediate

**For each concern:**
1. Record the observation, possible bias and alternative explanations.
2. Identify affected evidence or assumptions and apply the same standard in both directions.
3. Recompute only when a supported correction exists; distinguish new evidence from repeated use of the same evidence.
4. Report the prior/revised probability and uncertainty method, rationale, or “unchanged — insufficient evidence for a numerical update.”

Do not assign percentage-point penalties to bias labels or add them together: confirmation, availability and affect may describe the same underlying evidence error. The audit's output is an evidence trail and corrective action, not an automatic −45-point adjustment.

**Next:** Return to [menu](#interactive-menu)

---

## 6. Learn the Framework

**Deep dive into the methodology.**

### Resource Files

📄 **[Scout vs Soldier Mindset](resources/scout-vs-soldier.md)**
- Julia Galef's framework
- Motivated reasoning
- Intellectual honesty
- Identity and beliefs

📄 **[Cognitive Bias Catalog](resources/cognitive-bias-catalog.md)**
- 20+ major biases
- How they affect forecasting
- Detection methods
- Remediation strategies

📄 **[Debiasing Techniques](resources/debiasing-techniques.md)**
- Systematic debiasing process
- Pre-commitment strategies
- External accountability
- Algorithmic aids

**Next:** Return to [menu](#interactive-menu)

---

## Quick Reference

### The Scout Commandments

1. **Truth over comfort** - Accuracy beats wishful thinking
2. **Seek disconfirmation** - Try to prove yourself wrong
3. **Hold beliefs lightly** - Probabilistic, not binary
4. **Update incrementally** - Change mind with evidence
5. **Separate wanting from expecting** - Desire ≠ Forecast
6. **Check your work** - Run bias audits routinely
7. **Stay calibrated** - Track accuracy over time

> Scout mindset is the drive to see things as they are, not as you wish them to be.

---

## Resource Files

📁 **resources/**
- [scout-vs-soldier.md](resources/scout-vs-soldier.md) - Mindset framework
- [cognitive-bias-catalog.md](resources/cognitive-bias-catalog.md) - Comprehensive bias reference
- [debiasing-techniques.md](resources/debiasing-techniques.md) - Remediation strategies

---

**Ready to start? Choose a number from the [menu](#interactive-menu) above.**
