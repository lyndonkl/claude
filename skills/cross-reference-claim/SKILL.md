---
name: cross-reference-claim
description: Finds and cites a primary source for each substacker draft claim — original arXiv paper, official documentation, RFC, canonical textbook. Source hierarchy enforced — primary > secondary > tertiary > not-a-source. Records URL, title, passage/result that settles the claim. Use after provisional classify-claim; checks every claim, including high-confidence standard material. Trigger keywords — cross-reference, primary source, citation, arXiv, RFC, paper lookup, source hierarchy.
---

# Cross-Reference Claim

## Source hierarchy (enforced)

1. **Primary**: original arXiv paper, official docs (PyTorch, CUDA, Linux), RFC, ACM/IEEE proceedings, canonical textbook (*Deep Learning* Goodfellow et al., DDIA Kleppmann, Jurafsky & Martin).
2. **Secondary**: author's own blog/slides when they are the primary authority; well-maintained official implementation source.
3. **Tertiary**: Wikipedia (orientation only, never as the cite).
4. **Not a source**: random blog posts, Medium, X threads, unreviewed tutorials, other LLM outputs.

## Workflow

```
Per claim:
- [ ] Step 1: WebSearch with claim + likely source terms
- [ ] Step 2: WebFetch the primary candidate; extract the specific result/passage and determine whether it supports, refutes, or limits the claim
- [ ] Step 3: If paywalled or unavailable, seek an accessible primary version; secondary sources may guide the search but cannot complete verification
- [ ] Step 4: If sufficient primary evidence is unavailable within 10 min on one claim, mark could-not-verify; for a contested classification, check primary evidence for both sides
- [ ] Step 5: Return {verification_status, sources: [{url, title, passage_or_result, tier}], finding, attempted_queries}; return findings to the caller for classify-claim's finalization pass; do not restart its initial pass
```

A `verified` status means the primary-source check is complete, not that the claim is true. A refuted claim may be verified and classified `wrong`. Use `could-not-verify` when evidence is missing or insufficient; retain any sources found with their actual tiers and state the gap in `finding`. Do not fill absent source fields with invented values.

## Guardrails

1. Never cite a blog post as primary.
2. Never cite model's own recall as source.
3. Never invent a URL. `could-not-verify` with attempted-queries is better than fabrication.
4. 48h wall-clock cap is enforced at the agent level; per-claim cap is 10 minutes of research.
5. `could-not-verify` blocks both GO and GO-WITH-HEDGES. The review is `REVIEW-INCOMPLETE` unless a source-verified `wrong` claim already requires `NO-GO`; in that case report both the blocker and incomplete checks. The writer retains the publishing decision, but an incomplete review provides no clearance.
6. Primary source must contain the specific result/passage — not a reference to a result. Fetch the paper, not a blog that cites the paper.
