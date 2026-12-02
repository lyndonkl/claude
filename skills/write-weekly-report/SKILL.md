---
name: write-weekly-report
description: Composes the substacker final ops/growth-analyst/YYYY-WW-report.md from ingest + baseline + attribute + per-section + public-page outputs. Enforces 400-800 word budget, YAML frontmatter schema, six-section body structure. Truncates weakest sections first when over budget. Injects data-caveats from any degraded-mode flags upstream. Use as the final compose step of the weekly pipeline. Trigger keywords — weekly report, compose report, growth report, Monday report.
---

# Write Weekly Report

## Workflow

```
Compose weekly report:
- [ ] Step 1: Receive outputs from all upstream skills
- [ ] Step 2: Draft YAML frontmatter (week, coverage, csv_source, subs, baselines, one_number_to_watch, confidence)
- [ ] Step 3: Draft body in 6 sections (see format); preserve upstream comparison statuses, null scores, and caveats
- [ ] Step 4: Count words; if >800, truncate weakest sections first
- [ ] Step 5: Voice-check pass (no vanity phrases, no AI-slop openers)
- [ ] Step 6: Write file
```

## Output schema

```markdown
---
week: YYYY-WW
reported_on: YYYY-MM-DD
coverage: YYYY-MM-DD to YYYY-MM-DD
publication: {caller-supplied publication id}
data_source: chrome-scrape | csv-export
source_ref: {actual dashboard URL or export path}
csv_source: {actual export path or null for dashboard-only data}
subscribers_start: N
subscribers_end: N
delta_subscribers: N
open_rate_week: 0.NN | null
open_rate_baseline_4w: 0.NN | null
click_rate_week: 0.NN | null
click_rate_baseline_4w: 0.NN | null
baseline_comparisons: # one entry for every reported metric, copied from compute-baseline
  open_rate:
    status: ready | no-dispersion | not-yet-established | missing-current | invalid-baseline
    n_history: N
    iqr: number | null
    raw_delta: number | null
    z: number | null
    confidence: high | medium | null
  # Include click_rate, views_per_send, and weekly_sub_delta with the same fields.
posts_sent_this_week: N
one_number_to_watch: subscribers
confidence: high | medium | low
---

## Headline
1-2 sentences. The single thing worth knowing.

## Numbers in context
Subs, delta, open rate, click rate paired with available 4-week medians and explicit comparison statuses. Report a raw change in its units; for zero IQR, say "up 5 percentage points; normalized comparison unavailable (zero historical IQR)." No external comparisons.

## What worked / what didn't
Per assessed outlier post: plain-English attribution with confidence label. If no comparison is assessable, state that attribution was not assessed; do not call the week quiet or in-baseline. Valid metrics may still support their own named conclusions.

## Per section
Only if sections populated. Table + 1-2 sentence narrative per section.

## Hypothesis for next week
1-2 specific, falsifiable things to test.

## Data caveats
Missing columns, low-N warnings, no-dispersion or invalid-baseline statuses, and unassessed comparisons. Mandatory — say "no caveats" only if none apply.
```

## Word budget

Target 400–800 words. Hard ceiling 800.

Truncation priority (drop first if over 800):
1. Per-section narrative (keep table; drop prose)
2. Data caveats (keep 1-line summary; move detail to a linked stub)
3. Numbers in context (tighten to single table)
4. Attribution (keep outliers, drop near-baseline posts)

## Voice rules

- No "went viral" / "crushed it" / "blew up" / "massive week"
- For finite ready scores, describe "X IQR units above/below the baseline"; these scores are not standard-deviation (σ) z-scores. Reserve outlier language for assessed comparisons.
- Anti-vanity framing throughout
- `confidence: high` is rare — earn it with ≥2 channels converging

## Guardrails

1. Hard cap 800 words.
2. Every section present even if empty — mandatory schema.
3. No narrative where the underlying comparison is unassessed. Say "no material move by the IQR rule" only for ready scores below the threshold; null scores cannot support that conclusion.
4. Data caveats section is always present.
5. Voice-check pass before writing.
6. Frontmatter fields required: week, subscribers_start, subscribers_end, open/click rate + baselines, baseline_comparisons, one_number_to_watch, confidence. Preserve nulls rather than forcing template numbers. Report-level confidence cannot override a metric's null comparison confidence.
7. Copy publication identity, source mode/reference and observed coverage from the actual input. Never label another publication's data as the maintainer's, invent an export path for a scrape, or relabel current totals as historical weekly snapshots.
