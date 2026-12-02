---
name: fetch-public-page-stats
description: Uses WebFetch to pull publicly visible subscriber count and per-post public view count from substacker's Substack archive page and individual post URLs. Supplements the CSV when subscriber-count field is stale (>24h old) or when a post has public shares not yet reflected. Rate-limited to ≤10 fetches per invocation. Use when CSV subscribers-end field may have drifted or when external-share attribution needs a public signal. Trigger keywords — public stats, Substack public page, subscriber count check, post views supplement, WebFetch.
---

# Fetch Public Page Stats

Require the caller's publication identity/URL, verified public post URLs, and
the export's observation time and metric definitions. Never substitute an example
publication or infer an account from the repository maintainer. A missing URL
blocks only this supplement; the supplied export can still support its own checks.
Use only finite `ready` comparison scores to select outlier posts. Missing public
counters are `unavailable`, not zero; approximate counters retain their qualifier.

## Workflow

```
Supplement CSV with public-page data:
- [ ] Step 1: WebFetch the supplied public publication URL → record any visible subscriber count, its qualifier, URL, and retrieval time
- [ ] Step 2: For comparable counts, record signed public-minus-export delta and relative difference when the export count is nonzero. Flag absolute relative difference >5%; separately flag export age >24h. Staleness does not imply the public count is greater. A zero export denominator leaves relative difference unavailable.
- [ ] Step 3: For each post with finite ready |z| ≥ 1.0 (outliers), WebFetch its supplied/verified public URL
- [ ] Step 4: Extract public "N views" counter; compare to CSV views
- [ ] Step 5: Return publication identity, source URLs/timestamps, subscribers_public (nullable), comparability/status, signed deltas where supported, export_stale, and post_deltas
- [ ] Step 6: Cap: ≤10 WebFetch calls per invocation
```

## Use cases

- An export and later public counter show different observations. A numerical delta is meaningful only if both counters measure the same thing; even then, growth alone does not establish an external-share cause. Attribution needs independent referral/share evidence.
- Writer forgot to export but wants an unofficial check. Public subscriber count is the best available signal.
- Attribute-performance wants a verification signal for external-share hypothesis.

## Guardrails

1. **Cap at 10 WebFetch calls.** Substack soft-throttles.
2. Never fetch more than the public homepage + outlier-post URLs. No scraping.
3. If WebFetch fails or returns stale, note in data-caveats and proceed with CSV-only.
4. Don't use this skill to replace the CSV. It supplements. CSV is primary.
5. Confirm what each counter measures from the source; do not assume export views equal opens or public visits. If definitions differ or are unknown, report the observations side by side as non-comparable, without a numerical change or inferred referral source.
