---
name: cross-reference-claim
description: Checks a provisional technical claim against primary evidence. Use for every extracted claim before final classification, even when confidence is high. Report what the source supports, refutes or limits.
---

# Cross-Reference Claim

## Source hierarchy (enforced)

1. **Primary**: original arXiv paper, official docs (PyTorch, CUDA, Linux), RFC, ACM/IEEE proceedings, canonical textbook (*Deep Learning* Goodfellow et al., DDIA Kleppmann, Jurafsky & Martin).
2. **Secondary**: author's own blog/slides when they are the primary authority; well-maintained official implementation source.
3. **Tertiary**: Wikipedia (orientation only, never as the cite).
4. **Not a source**: random blog posts, Medium, X threads, unreviewed tutorials, other LLM outputs.

## Workflow

For each claim, allow at most ten minutes of research.

1. Read any supplied primary source first. Locate the exact passage or result that addresses the claim. For contested claims, check the primary evidence for both sides.
2. If evidence is missing and the caller permits web research, use `WebSearch` to locate the original work and `WebFetch` to inspect it, or equivalent available tools in Codex. Search by public terms. Keep unpublished wording and private material out of queries. If a source is unavailable, seek an accessible primary edition within the same permissions.
3. Decide whether the evidence supports, refutes or limits the claim. A search snippet, a secondary citation or prior knowledge alone cannot complete the check. If access is denied or evidence remains insufficient, return `could-not-verify`. Never attempt to bypass a denial.
4. Return `verification_status`, `sources`, `finding` and `attempted_queries` to the finalization pass of `classify-claim`. Record each source’s title, tier, passage or result and URL. For supplied material without a URL, use a null URL and a precise source locator such as a file and page. Leave the queries empty when no search ran. Do not repeat the initial classification.

A `verified` status means the primary-source check is complete, not that the claim is true. A refuted claim may be verified and classified `wrong`. Use `could-not-verify` when evidence is missing or insufficient; retain any sources found with their actual tiers and state the gap in `finding`. Do not fill absent source fields with invented values.

## Guardrails

1. Never cite a blog post as primary.
2. Never cite model's own recall as source.
3. Never invent a URL. `could-not-verify` with attempted-queries is better than fabrication.
4. 48h wall-clock cap is enforced at the agent level; per-claim cap is 10 minutes of research.
5. `could-not-verify` blocks both GO and GO-WITH-HEDGES. The review is `REVIEW-INCOMPLETE` unless a source-verified `wrong` claim already requires `NO-GO`; in that case report both the blocker and incomplete checks. The writer retains the publishing decision, but an incomplete review provides no clearance.
6. Locate the actual result in the primary source and record how to find it.
