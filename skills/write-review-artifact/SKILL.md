---
name: write-review-artifact
description: Composes the final Technical Reviewer artifact at ops/technical-reviewer/YYYY-MM-DD-{slug}-review.md. Enforces frontmatter schema, section order (Summary → Blockers → Claims → Boundary-Break Suggestions → Glossary Alignment → Could-Not-Verify → Research Log), go/no-go decision rule, and never-modify-draft principle. Use exactly once per Technical Reviewer run as the last step. Trigger keywords — write review, technical review artifact, compose review, claim review output.
---

# Write Review Artifact

## Output schema

```yaml
---
agent: technical-reviewer
version: 1.0
draft_path: corpus/drafts/{slug}.md
draft_sha256: {64 lowercase hex characters or null}
draft_digest_status: computed | caller-supplied | unavailable
draft_digest_source: {observed command/result or caller receipt, or null}
draft_revision: {caller-supplied immutable revision identifier or null}
reviewed_at: ISO8601
topic_hint: {string or null}
total_claims: N
counts:
  simplified-correct: N
  simplified-boundary: N
  wrong: N
  contested: N
  overclaim: N
unverified_claims: N                     # pending or could-not-verify claims
blocked_checks: []                      # required checks not completed
blockers: N                              # count of source-verified wrong claims
glossary_alignment_notes: N
go_no_go: GO | GO-WITH-HEDGES | NO-GO | REVIEW-INCOMPLETE
timebox_used_hours: N.N
---
```

`counts` includes only finalized, source-verified classifications. Preserve provisional buckets in the claim table, but count those claims under `unverified_claims`, not under a final bucket. Check that the five classification counts plus `unverified_claims` equal `total_claims`.

## Draft identity and destination

Use a real digest of the exact reviewed file bytes, including frontmatter, only if it was computed by an available authorized tool or supplied by the caller with a receipt identifying the same draft path and immutable revision/snapshot. Record its provenance; never claim a caller-supplied digest was computed or independently verified here. A valid-looking hex string alone is not a receipt. The Technical Reviewer does not have Bash, so request that receipt from its caller; do not simulate hash computation or add tools implicitly.

If the digest or its binding to the reviewed revision is unavailable, write `draft_sha256: null`, `draft_digest_status: unavailable`, and add `draft identity unverified` to `blocked_checks`. Still deliver the evidence review with NO-GO if a proven blocker exists, otherwise REVIEW-INCOMPLETE. A changed draft requires a new review; a prior GO applies only to its recorded revision.

Resolve the review directory under the caller's workspace mapping. Read existing artifacts before choosing a destination. Use `{date}-{slug}-review.md` if free; otherwise choose the next unused `-vN` suffix (v2, v3, ...), including when identity is unavailable. Reuse an existing path only when the caller explicitly identifies that review for resume/replacement and its recorded draft identity matches. Do not overwrite a previous revision or assume `-v2` is free. Read the written artifact back before returning its actual path.

## Body sections (exact order, no exceptions)

1. `## Summary` — one paragraph, plain English, counts + verdict.
2. `## Blockers` — every source-verified `wrong` claim, numbered, excerpt + why-wrong + primary source + suggested fix. Empty section if zero.
3. `## Claims` — full per-claim table: #, verbatim excerpt, location, classification (mark provisional when unverified), confidence, verification_status, primary_sources, action, note. Preserve author annotations without changing the evidence verdict.
4. `## Boundary-Break Suggestions` — for every source-verified `simplified-boundary`.
5. `## Glossary Alignment` — terms where writer's glossary diverges from field. Empty if zero.
6. `## Could-Not-Verify` — every unverified claim and blocked required check, with missing evidence and next owner/action. Include unfinished checks after the timebox, even when a wrong claim already makes the verdict NO-GO.
7. `## Research Log` — queries run, sources fetched, time spent. Audit trail.

## Go/no-go rule (mechanical)

- `blockers = count(source-verified wrong claims)`.
- If `blockers > 0` → `NO-GO`; still list all incomplete checks.
- Else if `unverified_claims > 0` or `blocked_checks` is nonempty → `REVIEW-INCOMPLETE`.
- Else if finalized `contested + overclaim > 0` → `GO-WITH-HEDGES`.
- Else → `GO`.

For example, an annotated false claim backed by a refuting primary source is still NO-GO. A missing source with no proven wrong claim is REVIEW-INCOMPLETE. A verified contested claim with both sides sourced can receive GO-WITH-HEDGES only when all required checks are complete.

## Guardrails

1. Never emit a positive verdict with a proven wrong claim, an unverified claim, or a blocked required check. Returning the artifact for writer review does not authorize publishing.
2. Never omit Could-Not-Verify section, even empty — an empty section is the positive signal.
3. Never modify the draft. Only write to the review path.
4. Record the actual digest and its provenance, or null plus the blocked identity check; never fabricate a hash.
5. Body sections in the exact order above. No interleaving.
6. Preserve prior reviews using the destination policy above; date and slug alone do not establish draft identity or authorize replacement.
