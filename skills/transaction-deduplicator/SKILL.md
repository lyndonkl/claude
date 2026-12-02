---
name: transaction-deduplicator
description: Detects and removes duplicate transactions across overlapping bank, credit-card, and brokerage statement imports using signed transaction identity, source coverage and one-to-one occurrence matching; date-tolerant or fuzzy candidates require review. Emits a list of new transactions to commit, a list of suppressed duplicates with their reasons, and a list of suspicious near-duplicates that need human review. Use when ingesting financial statements that may overlap prior drops, merging multiple export sources for the same account, or when user mentions duplicate transactions, deduping a transaction file, or reconciling overlapping statements.
---

# Transaction Deduplicator

## Table of Contents
- [Overview](#overview)
- [Input contract](#input-contract)
- [The dedupe key](#the-dedupe-key)
- [Workflow](#workflow)
- [Near-duplicate handling](#near-duplicate-handling)
- [Output contract](#output-contract)
- [Guardrails](#guardrails)

## Overview

Statement drops often overlap. A monthly statement covers December 15–January 14 and a supplied export covers January 1–January 31; transactions dated January 1–14 may appear in both. This skill identifies those duplicates without losing legitimate same-day same-amount same-merchant repeat charges (e.g., two coffees in one day).

## Input contract

The caller provides:

- `incoming` — array of newly extracted transactions: `{date, post_date, account_id, amount_cents, description_raw, source}`.
- `existing` — array of transactions already in the store with the same fields plus `id`.
- `source_context` — source IDs and evidence of their account/date coverage, date convention (`transaction` versus `posted`), extraction completeness, and stable institution transaction IDs or source-file hash + row locator where available. Do not invent IDs or declare source overlap from similar rows alone.

Require valid dates, signed integer cents and account identity. Missing identity/coverage needed for a candidate match goes to `review`, not automatic suppression. Process one identified incoming source batch at a time; do not concatenate overlapping source exports and treat all their rows as distinct same-source occurrences. The caller may process subsequent source batches against the store after earlier accepted additions.

## The dedupe key

The candidate index is:

```
(account_id, signed_amount_cents, description_normalized)
```

Normalization (uppercase, strip vendor codes/geo/dates, collapse spaces) is for **candidate discovery**, not proof of identity. Refunds with the opposite sign never match purchases. A suppressed duplicate needs either a consistent stable institution transaction ID, the same source-file hash + row locator, or the occurrence-matching proof below. Conflicting amount/account/date data for a claimed stable ID requires review.

## Workflow

```
Dedupe Progress:
- [ ] Step 1: Validate identities, signs, dates and source context
- [ ] Step 2: Match stable transaction/source-row identities where supplied
- [ ] Step 3: Build remaining candidate groups by signed key and comparable dates
- [ ] Step 4: Pair occurrences one-to-one only with exact-row and coverage evidence
- [ ] Step 5: Send ambiguous/fuzzy candidates to review; preserve unmatched new rows
- [ ] Step 6: Validate a complete partition and return lineage/counts
```

### Steps 1–2 — Strong identities

Check institution IDs within the same account, or an identical source hash + row locator. Suppress a consistent repeated occurrence and link the existing ID. Distinct stable institution IDs are distinct transactions even if dates/amounts/descriptions coincide. Do not merge them by the fallback key. A repeated stable ID within the incoming file is a source/extraction anomaly for review unless an identical source-row repeat is demonstrable; it is not evidence of two genuine charges.

### Step 3 — Dates and candidates

Use comparable transaction dates when both sources supply them, or comparable posted dates when both do. Preserve both dates and document the comparison used; never take `min(date, post_date)`, which silently changes their meaning. If only different date conventions are available, a difference of at most 1 day can identify a **review candidate**, not an automatic duplicate. Unknown date conventions require review for plausible overlaps.

### Step 4 — One-to-one occurrence matching

For fallback suppression, require the same account, signed amount, exact raw description apart from harmless whitespace/case, and exact comparable date. Also require source evidence that both imports fully cover that date/account and represent overlapping copies of that ledger. A normalized-merchant match or date proximity alone is insufficient.

Apply multiplicity handling to **every** eligible group, including `N = 1`, where N is the number of unmatched existing occurrences and M the incoming count. Pair at most `min(N, M)` occurrences one-to-one in a stable order (existing ID, incoming source-row order). Each existing occurrence can suppress at most one incoming occurrence; each incoming belongs to one output bucket. If M > N, only the first N proven overlapping occurrences are suppressed; the remaining M − N are new. Thus one existing coffee charge plus two identical incoming coffee charges yields one duplicate and one new charge, not two suppressed rows.

If incomplete coverage, incompatible source identity or multiple possible cross-date pairings prevent that proof, put the affected candidates in `review` with the uncertainty. Do not guess which existing transaction to consume. Within a single source, identical-looking rows without identical source-row identity remain separate occurrences.

### Step 5 — Near-duplicate review

After exact pairing, use fuzzy scores only to prioritize unresolved same-account, same-sign candidates within 1 day. Never suppress automatically because a similarity score exceeds a threshold.

- Amount similarity: 1.0 if equal, 0.9 if within 100 cents or 2%, 0.5 if within 500 cents or 10%, otherwise 0.0. For relative differences use `abs(a-b)/max(abs(a),abs(b))`; handle both zero as equal.
- Description: Jaccard similarity of normalized token sets; empty token sets provide no identity evidence.
- Date: 1.0 on the same comparable date, 0.7 within 1 day.
- `near_dup_score = .4*amount + .4*description + .2*date`.

Scores ≥ .7 go to review, including .95–1.0. A 100-cent amount discrepancy can score .96 with identical description/date and is still a review, never proof of a duplicate. Lower scores without another identity conflict are new. Never compare opposite signs or different accounts as duplicates.

A pending/final pair or changed merchant string may suggest a correction, but the method does not delete either record or establish finality solely from a populated `post_date`. Return both raw records and a suggested action. Any replacement of committed data requires the caller's approved correction workflow and retained lineage.

### Step 6 — Return validation

Every incoming index occurs exactly once in `new`, `duplicates`, or `review`; counts must sum to `incoming_total`. Duplicate lineage names the specific existing occurrence and identity/coverage evidence. Re-running against unchanged inputs returns the same partition without modifying `existing`.

## Output contract

```json
{
  "new": [
    { "incoming_index": 0, "decision": "new" }
  ],
  "duplicates": [
    {
      "incoming_index": 1,
      "decision": "duplicate",
      "duplicate_of": "tx_20251220_003",
      "reason": "exact signed row/date; complete overlapping source coverage; paired one-to-one"
    }
  ],
  "review": [
    {
      "incoming_index": 2,
      "matched_existing_id": "tx_20260108_005",
      "near_dup_score": 0.96,
      "diff": {
        "amount_cents": [-4500, -4583],
        "description_raw": ["AMAZON", "AMAZON"]
      },
      "suggested_action": "keep_both",
      "rationale": "same merchant/date but different signed amounts; retain existing and hold incoming for identity review"
    }
  ],
  "summary": {
    "incoming_total": 3,
    "new_count": 1,
    "duplicate_count": 1,
    "review_count": 1
  }
}
```

## Guardrails

- **Sign matters.** Never collapse a refund and a purchase by absolute value. Use signed amount in the key.
- **Date tolerance is review-only.** Automatic fallback pairing requires exact comparable dates and coverage proof; fuzzy candidate discovery stops at 1 day.
- **Same-account only.** Never dedupe across accounts. A $50 transfer out of checking and a $50 deposit into savings are two records, not one duplicate.
- **Preserve raw description in review.** Show both `description_raw` strings to the human; do not show the normalized form.
- **Idempotency.** Running the dedupe on the same input twice produces the same output. The skill never mutates `existing`.
- **Audit.** For every suppressed duplicate, log `duplicate_of` so the user can trace why a transaction did not appear in the new import.
