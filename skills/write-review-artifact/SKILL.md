---
name: write-review-artifact
description: Creates a new technical review report for an editorially approved Substack draft. Use after claim checks to record the evidence, incomplete checks and verdict for the exact revision. Use the editor for voice review.
---

# Write Review Artifact

## Output schema

Fill in the actual paths, revision, counts, date, time and verdict before saving. The template starts with no digest receipt.

```yaml
---
agent: technical-reviewer
version: 1.0
draft_path: "corpus/drafts/{slug}.md"
draft_sha256: null                     # 64 lowercase hex characters with a matching receipt
draft_digest_status: unavailable       # caller-supplied | unavailable for this role
draft_digest_source: null              # receipt reference if supplied
draft_revision: "{caller-supplied immutable revision identifier}"
editor_review_path: "{workspace-relative path of the approval report}"
reviewed_at: ISO8601
topic_hint: null                       # topic if supplied
total_claims: N
counts:
  simplified-correct: N
  simplified-boundary: N
  wrong: N
  contested: N
  overclaim: N
unverified_claims: N                     # pending or could-not-verify claims
blocked_checks: ["draft identity unverified"] # all incomplete checks, [] if none
blockers: N                              # count of source-verified wrong claims
glossary_alignment_notes: N
go_no_go: REVIEW-INCOMPLETE           # GO | GO-WITH-HEDGES | NO-GO | REVIEW-INCOMPLETE
timebox_used_hours: N.N
---
```

`counts` includes only finalized, source-verified classifications. Preserve provisional buckets in the claim table, but count those claims under `unverified_claims`, not under a final bucket. Check that the five classification counts plus `unverified_claims` equal `total_claims`.

## Draft identity and destination

Before saving, reread the draft and check the current editor report at `editor_review_path`. It must record `agent: editor`, `verdict: go`, `blockers: 0` and `blocked_checks: []` for this saved `draft_path` and immutable `draft_revision`. Require the caller’s binding of that revision to the reviewed text. A null path, superseded decision, conflicting receipt or changed text invalidates the handoff. Stop without saving or issuing a verdict and return the discrepancy to the caller.

Use only the caller’s SHA-256 receipt bound to the exact reviewed file bytes including front matter, path and immutable revision. Record `draft_digest_status: caller-supplied` and the receipt source. Never compute a digest here, treat a bare string as a receipt or claim independent verification. If the editor recorded a digest, compare it to the current receipt. Stop on disagreement.

If the receipt is unavailable for an otherwise approved snapshot, record `draft_sha256: null`, `draft_digest_status: unavailable`, `draft_digest_source: null` and `draft identity unverified` in `blocked_checks`. Report NO-GO for a proven blocker or REVIEW-INCOMPLETE otherwise. A changed draft needs fresh editorial and technical reviews.

Resolve `ops/technical-reviewer/` under the caller’s workspace mapping. Check for existing reports. Use `YYYY-MM-DD-{slug}-review.md` if unused. On collision, check `YYYY-MM-DD-{slug}-review-v2.md`, then v3 and so on. Create one new report, even for a resumed or incomplete review. Recheck the destination before creation. Never replace a file. If a safe new path cannot be established, return the findings in chat and say no report was saved. Read back the new report before returning its actual path.

## Body sections (exact order, no exceptions)

1. `## Summary` — one paragraph, plain English, counts + verdict.
2. `## Blockers` — every source-verified `wrong` claim, numbered, excerpt + why-wrong + primary source + suggested fix. Empty section if zero.
3. `## Claims` — full per-claim table: #, verbatim excerpt, location, classification (mark provisional when unverified), confidence, verification_status, primary_sources, action, note. Preserve author annotations without changing the evidence verdict.
4. `## Boundary-Break Suggestions` — for every source-verified `simplified-boundary`.
5. `## Glossary Alignment` — terms where writer's glossary diverges from field. Empty if zero.
6. `## Could-Not-Verify` — every unverified claim and blocked required check, with missing evidence and next owner/action. Include unfinished checks after the timebox, even when a wrong claim already makes the verdict NO-GO.
7. `## Research Log` — actual queries, sources retrieved or supplied, time spent and limits encountered.

## Go/no-go rule (mechanical)

- `blockers = count(source-verified wrong claims)`.
- If `blockers > 0` → `NO-GO`; still list all incomplete checks.
- Else if `unverified_claims > 0` or `blocked_checks` is nonempty → `REVIEW-INCOMPLETE`.
- Else if finalized `contested + overclaim > 0` → `GO-WITH-HEDGES`.
- Else → `GO`.

For example, an annotated false claim backed by a refuting primary source is still NO-GO. A missing source with no proven wrong claim is REVIEW-INCOMPLETE. A verified contested claim with both sides sourced can receive GO-WITH-HEDGES only when all required checks are complete.

## Guardrails

1. Never emit a positive verdict with a proven wrong claim, an unverified claim, or a blocked required check. Returning the artifact for writer review does not authorize publishing.
2. Include the Could-Not-Verify section even when it is empty.
3. Never modify the draft. Only write to the review path.
4. Record the caller’s receipt or the blocked identity check. Never fabricate a hash.
5. Body sections in the exact order above. No interleaving.
6. Preserve every previous report. Never identify a draft by date and slug alone.
