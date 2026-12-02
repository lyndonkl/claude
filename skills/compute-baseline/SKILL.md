---
name: compute-baseline
description: Computes substacker's rolling 4-week median and IQR for open rate, click rate, views-per-send, and weekly subscriber delta. Returns per-metric comparison status and a nullable IQR-normalized score; distinguishes cold start, missing current data, and zero dispersion. Use after ingest-substack-csv or fetch-substack-stats for weekly performance comparison. Trigger keywords — baseline, rolling median, z-score, cold start, per-metric comparison.
---

# Compute Baseline

## Inputs and workflow

Use the current `WeekExport` plus archived exports from the four preceding calendar weeks. Exclude the current week even if it has already been archived; duplicate exports do not create extra observations. Compare the same metric definition, aggregation, and units across weeks. Count valid historical observations per metric; missing values are not zero.

```
Per metric (open_rate, click_rate, views_per_send, weekly_sub_delta):
- [ ] Step 1: Collect valid observations from the four prior weeks; record n_history
- [ ] Step 2: If n_history < 4, return not-yet-established with z/confidence null
- [ ] Step 3: Otherwise compute median_4w, trimmed_median, and IQR; retain the quartile/trim rule used
- [ ] Step 4: Check that current is present and finite; otherwise return missing-current
- [ ] Step 5: Compute raw_delta = current - median_4w; test IQR before division
- [ ] Step 6: IQR = 0 → no-dispersion, z/confidence null; IQR > 0 → ready, z = raw_delta / IQR
- [ ] Step 7: Emit all metric records and caveats; continue unaffected metrics
```

`trimmed_median` is a supplemental diagnostic (drop one outlier using the recorded rule), not a silent replacement for `median_4w` in the score. An invalid/negative/non-finite IQR is an input/calculation error: return `invalid-baseline`, retain its reason, and do not divide. If the positive-IQR division produces a non-finite result, use the same error status with null z/confidence; never emit infinity as a ready score.

## Per-metric result

Retain these fields for each metric. Only `ready` authorizes normalized comparisons:

| Condition | `status` | `z` | `confidence` | Reportable observation |
|---|---|---|---|---|
| Fewer than four valid prior weeks | `not-yet-established` | `null` | `null` | Current value if known; baseline not yet established |
| Four valid prior weeks, current missing/non-finite | `missing-current` | `null` | `null` | Historical median/IQR only |
| Four valid prior weeks, IQR = 0 | `no-dispersion` | `null` | `null` | Current, median, and raw delta; normalized comparison unavailable |
| Valid inputs and IQR > 0 | `ready` | Finite normalized score | `high` or `medium`, with rationale | Current, baseline, raw delta, and normalized comparison |
| Invalid computed dispersion | `invalid-baseline` | `null` | `null` | Error/caveat; no normalized conclusion |

Baseline confidence describes the comparison, not the certainty of a causal explanation. Positive low IQR may support high confidence only with a stated rationale; **zero IQR never yields high confidence**. The four metric records are independent. Top-level `cold_start` is true if any metric is `not-yet-established`; all other limitations remain explicit in their per-metric status.

Example: four prior weekly open rates are all 0.50; this week's rate is 0.55:

```json
{
  "open_rate": {
    "current": 0.55, "n_history": 4,
    "median_4w": 0.50, "trimmed_median": 0.50, "iqr": 0,
    "raw_delta": 0.05, "z": null, "confidence": null,
    "status": "no-dispersion"
  },
  "cold_start": false
}
```

Emit the same fields for `click_rate`, `views_per_send`, and `weekly_sub_delta`. Unavailable numerical fields are `null`. With the same history and current 0.50, `raw_delta` is 0 but `z` remains `null`: zero divided by zero is still undefined.

## Downstream contract and guardrails

1. Only compare the writer's own trajectory. No external benchmarks.
2. Never substitute zero, infinity, an epsilon denominator, or a made-up confidence for unavailable `z`. Do not classify an undefined comparison as on-baseline or an outlier.
3. `attribute-performance` applies its `|z| >= 1.0` threshold only to finite `ready` scores; other statuses are reported as unassessed comparisons, without baseline-based attribution.
4. `per-section-tracking` uses the same guards. A four-week pruning signal requires four valid scores from the stated window; do not average away missing/no-dispersion weeks.
5. `write-weekly-report` preserves the status and nulls. Describe raw change with units (for rates, percentage points) and explicitly say when no normalized comparison is available.
6. Do not recompute earlier weeks' baselines. Each belongs to its own preceding four-week window; never use the current week to fill history.
