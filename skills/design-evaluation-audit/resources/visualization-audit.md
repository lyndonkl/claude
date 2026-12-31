# Visualization Audit Framework

## Identify which claim is under review

[Munzner](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/) distinguishes four levels. Assess the relevant ones separately. Record the claim, observed evidence, uncertainty and next test. The display score below covers only the visible design.

| Claim | Evidence to seek | Example of a mismatch |
|---|---|---|
| The proposed decision meets a real need | Observe work or review a practitioner’s account. | A popular chart may be irrelevant to the person assigning carts. |
| The data and operation represent the decision | Compare with a known case. Inspect IDs, grain, units, denominators and missingness. | A ranking by daily returns can miss a busy hour. |
| The encoding and controls support the task | Compare alternatives with a known answer. Test at final size and with accessible input methods. | A beautiful view can hide the selected record on a sort. |
| The computation works within constraints | Check results against a hand calculation and time representative inputs. | A quick render can show stale data. |

**Worked review.** A manager reports a fast dashboard. The screenshot shows daily totals of 100 for both desks. The task is to locate overload at a capacity of 30 books per hour. Four observed counts of 25, 25, 25, 25 and 10, 10, 10, 70 give equal totals. Only the second desk exceeds capacity. Review the hourly series with a common reference line. The arithmetic exposes a data and task mismatch. The screenshot leaves the performance claim unverified.

For interactions, try a missing value, a filter reset and a sort after selection. Check that the same ID stays selected, the denominator reflects the visible population and magnified areas are distinguishable from measured amounts. Inspect the text alternative and availability of essential details without color or a mouse. Mark any unrun checks explicitly.

## Criterion 1: Clarity

**Question:** Is the visualization immediately understandable and unambiguous?

### Checklist

- [ ] Is main message obvious or clearly annotated?
- [ ] Are axes labeled with units?
- [ ] Is legend clear and necessary? (or use direct labels if possible)
- [ ] Is title descriptive? (conveys what's being shown)
- [ ] Are annotations used to guide interpretation?
- [ ] Is chart type appropriate for the message?

### Test Method

**First impression.** For a glanceable summary, try showing it for five seconds and asking for the main point. For exploration, give the reader a representative question and time appropriate to the task.
- **Pass:** Correctly identify main insight
- **Fail:** Confused or remember decorative elements

### Scoring

- **5:** Clear interpretation and labels within the intended reading time
- **4:** Clear with minor improvements needed (e.g., better title)
- **3:** Understandable but requires effort
- **2:** Ambiguous or missing critical labels
- **1:** Incomprehensible

---

## Criterion 2: Efficiency

**Question:** Can users extract information with minimal cognitive effort?

### Checklist

- [ ] Can readers distinguish identity, order and quantity without inferring unsupported differences?
- [ ] Is chart type matched to user task? (compare → bar, trend → line, distribution → histogram)
- [ ] Is comparison easy? (common baseline, aligned scales)
- [ ] Is cross-referencing minimized? (direct labels instead of legend lookups)
- [ ] Are cognitive shortcuts enabled? (sorting by value, highlighting key points)

### Test Method

**Encoding check.** Name the comparison. For close quantities, compare with positions on a shared scale. For category identification, check labels and distinguishability. A grid may reveal a broad pattern efficiently while obscuring precise values. Judge it against the intended task.

### Scoring

- **5:** Optimal encoding, zero wasted cognitive effort
- **4:** Appropriate with minor inefficiencies
- **3:** Works but more effort than necessary
- **2:** Poor encoding choice (pie when bar would be better)
- **1:** Wrong chart type for task

---

## Criterion 3: Integrity

**Question:** Is the visualization truthful and free from misleading distortions?

### Checklist

- [ ] Do bars representing magnitude extend from zero? Are endpoints explicit for intervals?
- [ ] Are scale intervals uniform?
- [ ] Is data complete? (not cherry-picked dates hiding context)
- [ ] Are comparisons fair? (same scale for compared items)
- [ ] Is context provided? (baselines, historical comparison, benchmarks)
- [ ] Are limitations noted? (sample size, data source, margin of error)

### Integrity Tests

1. **Axis test:** Check the length baseline for horizontal or vertical bars. Labeling a truncated baseline does not repair the length distortion. For close values use explicitly scaled dots.
2. **Completeness test:** Is full relevant time period shown?
3. **Fairness test:** Are compared items on same scale?

### Scoring

- **5:** Completely honest, full context provided
- **4:** Honest with minor context improvements possible
- **3:** Not misleading but could provide more context
- **2:** Distortions present (truncated axis, cherry-picked data)
- **1:** Actively misleading (severe distortions, no context)

**CRITICAL:** Scores below 3 on integrity are unacceptable — fix immediately.

---

## Criterion 4: Aesthetics

**Question:** Is the visualization visually pleasing and appropriate for context?

### Checklist

- [ ] Is visual design professional and polished?
- [ ] Is color palette appropriate? (not garish, suits content tone)
- [ ] Is whitespace used effectively? (not cramped, not wasteful)
- [ ] Are typography choices appropriate? (readable, professional)
- [ ] Does style match context? (serious for finance, friendly for consumer)

### Scoring

- **5:** Beautiful and appropriate, enhances engagement
- **4:** Pleasant and professional
- **3:** Acceptable, not ugly but not polished
- **2:** Amateurish or inappropriate style
- **1:** Ugly or completely inappropriate

**Trade-off note:** If forced to choose, prioritize Clarity and Integrity over Aesthetics.

---

## Using the 4-Criteria Framework

### Process

**Step 1: Evaluate each criterion independently**
- Score Clarity (1-5)
- Score Efficiency (1-5)
- Score Integrity (1-5)
- Score Aesthetics (1-5)

**Step 2: Calculate average when all four scores have evidence**
- Mark missing evidence unassessed. Withhold the aggregate and pass until the missing score can be justified.
- Average = (Clarity + Efficiency + Integrity + Aesthetics) / 4
- **Pass threshold:** ≥3.5 average AND every criterion ≥3
- **Blocking failures:** Any individual score <3 prevents an overall pass; fix by the severity order below and re-score the affected criteria. A high average cannot compensate for a failed dimension.

**Step 3: Identify weakest dimension** — primary improvement target

**Step 4: Prioritize fixes**
1. CRITICAL: Integrity < 3 (fix immediately)
2. HIGH: Clarity or Efficiency < 3
3. MEDIUM: Aesthetics < 3
4. LOW: Scores 3-4 (optimization)

**Step 5: Verify fixes don't harm other dimensions**

---

## Examples

### Example 1: Dashboard Review

**Context:** Team dashboard with 20 metrics, users overwhelmed

**Results:**
- ❌ Visibility: Too cluttered, 20 equal-weight metrics
- ❌ Hierarchy: Everything same size, alerts not prominent
- ❌ Chunking: 15 ungrouped metrics
- ❌ Simplicity: Chartjunk (gridlines, 3D, gradients)
- ✓ Feedback: Hover states present

**Fixes:** Reduce to 3-4 primary KPIs top-left, group others, remove chartjunk, show active filters.

### Example 2: Bar Chart Audit

**Context:** Q4 sales bar chart for presentation

**Scores:**
- Clarity: 4/5 — Clear labels, direct annotations
- Efficiency: 5/5 — Position/length encoding, sorted descending
- Integrity: 2/5 — ❌ Y-axis starts at 80 (exaggerates differences), no historical context
- Aesthetics: 4/5 — Clean, professional

**Average:** 3.75 meets the average threshold, but the overall verdict is **FAIL** because Integrity <3. This is a CRITICAL fix; do not mark the chart passed until it is corrected and re-evaluated.

**Fixes:** Start y-axis at zero, add Q3 baseline, annotate top performer.

**Recheck.** Verify the revised chart and rescore it before reporting a new verdict.
