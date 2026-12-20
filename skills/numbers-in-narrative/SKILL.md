---
name: numbers-in-narrative
description: Checks how a nonfiction draft presents quantities, comparisons, uncertainty and chart claims. Use for dense statistics, benchmarks, estimates or forecasts when units, denominators, rounding, caveats or changes in scope could affect what a reader concludes.
---

# Numbers in narrative

A comparison tells readers what a number means. Specify what was counted, who or what was eligible, when and where it was measured, and how the comparison was made. Changing any of those choices can change the story even when the figures are accurate.

**For a coaching question**, discuss the particular comparison in chat. Identify what a reader might infer, what the figure supports and the most important missing context. If needed, ask one question and wait. Leave the wording to the writer. Do not create files or start the full review.

**For a full review**, obtain the passage, unrounded source values with references, and the claims readers may act on. State any missing inputs and limit the review accordingly. Edit prose only when authorized. A source reference establishes provenance. Do not claim independent verification, confirmation or fact-checking.

## 1. Define the comparison

Import the existing Frame Lock from `narrative-evidence-ledger` verbatim. If absent, follow its [procedure](../narrative-evidence-ledger/resources/frame-lock.md) before drafting. Record the unit, denominator, time window and population boundary, with a rejected alternative and reason for each. Reopen the ledger before changing any of them.

When groups differ in size by more than roughly a factor of two, compare rates first and show counts as supporting information. If the denominator changes, show the underlying numerator and denominator alongside the rate. Without them, a change in the rate may be misread as a change in the count.

## 2. Trace every number

Record the original value, the precision of its source and an external pointer for each number. Locate the document page, table cell, query or row range and the retrieval date as appropriate. An earlier draft or generated summary cannot serve as evidence.

Classify each figure along three independent dimensions. Was it observed or derived? Measured or modelled? Contested or uncontested? Compute every total and rate from the original values. Record how each displayed value was rounded. See [quantity and denominator checks](resources/quantitative-fidelity.md).

## 3. Help the reader make the comparison

Use the [worked examples](resources/number-landing.md) and check every paragraph that carries data.

1. State the context and direction of a change before its magnitude. Keep the baseline, denominator, peer, reference value or physical comparison in view.
2. For narrative prose, use a working limit of three numbers per paragraph and one per sentence. Move surplus figures to a table, exhibit or footnote. State any adjustment for the audience or a required comparison.
3. Choose a meaningful scale such as time per shipment or requests per second. Define precise terms once. Replace a technical term only when the meaning survives.
4. Round if readers will reach the same conclusion. An increase of 105% more than doubles a positive baseline. A final value of 105% of baseline is only 5% higher. Preserve the distinction.
5. When opening a system story with one person, incident or measurement, give the distribution and say how representative that instance is in the next sentence. If it is unknown, say so and limit the claim.
6. Do not infer a group's motives from an aggregate. Identify measured behavior, documented decisions or a mechanism. Use at most one explicitly marked figurative shorthand.

## 4. Explain uncertainty where readers need it

For each consequential claim, identify the dominant source of uncertainty. State what would have to be true for the observed difference to disappear. Give uncertainty a separate discussion when it could change the conclusion. Otherwise place the limitation with the affected claim or exhibit. Keep material caveats visible outside the methods section.

| Dominant uncertainty | Treatment |
|---|---|
| Sampling | Give an interval or a supported frequency in the exhibit annotation. |
| Measurement | Give the range or precision both in the first sentence using the figure and in the caption. |
| Model or specification | Compare at least two defensible specifications side by side. Explain consequential disagreement separately. |
| Coverage or missing data | Mark missing observations on the exhibit, count them and identify the excluded population. |
| Contested sources | Give both figures and sources together. Explain any preference. Show distinct series and discuss opposing directions separately. |

### Likelihood and confidence

Use probability bands only for judgments on which someone might act and only when the evidence supports a band. Introduce one convention before the first such judgment. Coordinate with `narrative-fallacy-guard`. The [ICD 203 vocabulary, page 5](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf#page=5) gives two alternative sets. Choose one column for the piece and use it consistently. If using another published convention, use it throughout.

| Likelihood | Alternative wording | Band |
|---|---|---|
| Almost no chance | Remote | 1–5% |
| Very unlikely | Highly improbable | 5–20% |
| Unlikely | Improbable | 20–45% |
| Roughly even chance | Roughly even odds | 45–55% |
| Likely | Probable | 55–80% |
| Very likely | Highly probable | 80–95% |
| Almost certain | Nearly certain | 95–99% |

Likelihood describes how probable an outcome is. State confidence in the evidence separately, in another sentence. This library uses LOW for one source or conflicting directions, MODERATE for several consistent sources with known gaps, and HIGH for replicated primary evidence. Never attach a probability that conflicts with the chosen term.

## 5. Check each exhibit on its own

Before drawing a chart, write its claim as a declarative title the plotted values can support or contradict. For each annotation, privately identify the marks that could disprove it. Remove any annotation the chart cannot substantiate.

Label where measurements end and estimates, models or projections begin. Include the source and the relevant caveat. Check that the chart still conveys the claim and its limits when isolated from the text. Keep encodings consistent across exhibits. See the [exhibit specification](resources/uncertainty-and-exhibits.md) for density and annotation checks.

## 6. Audit the finished sequence

- List the numbers and their denominators in reading order. Reverse any accidental switch. Explain a deliberate change and revisit the Frame Lock.
- Recompute totals, shares and ratios from unrounded source values. Check displayed sums and disclose unavoidable rounding differences.
- Record omitted figures and review them together for missing counterexamples, excluded regions or reversals. Keep the strongest contrary figure within one exhibit of the relevant claim.
- Count qualified sentences. Above roughly one in four, revisit the evidence and how uncertainty is explained. Preserve all necessary qualifications.
- Apply the fidelity checks below. Report unresolved defects and any part of the review that could not be completed.

### Fidelity checks

| Risk | Requirement |
|---|---|
| Excess precision | Keep the source's precision or less. Never turn qualitative amounts such as “several” into invented counts. |
| Relative versus absolute size | Give the base for a relative change, especially when it is small. Distinguish percentage points from relative percentages. A change from 4% to 6% is two percentage points. Relative to the starting rate, that is a 50% increase. Choose the relevant comparison. |
| Conflicting figures | Give both values and sources in the same sentence even if it exceeds the usual count. Never average a disagreement or silently select one. |
| Model output | Identify a projection, simulation, fit or estimate explicitly before the reader could mistake it for an observation. |
| Two observations | Describe the difference. A continuing trend or acceleration requires more evidence. |
| Range | Retain the interval or explicitly identify the midpoint as such. |
| Limited support | Avoid leading on extremes from a handful of observations or a single period. Check whether small denominators make a rate unstable. |

## Return the review

Include the Frame Lock, revised wording if requested, uncertainty decisions, chart claims and titles, annotation tests and projection boundaries, denominator sweep, recomputations, omission log and defects. Use the [review rubric](resources/evaluators/rubric_numbers_in_narrative.json) for a complete review. Minimum average 3.5.

Related methods include `narrative-fidelity-audit` for the full narrative, `visual-storytelling-design` for presentation, `cognitive-fallacies-guard` for chart encoding and `writing-revision` for subsequent prose edits.
