---
name: classify-claim
description: Assigns each extracted claim to one of five buckets — simplified-correct, simplified-boundary, wrong, contested, overclaim — with low/medium/high confidence and one-sentence rationale. Initial classification is provisional; primary-source verification can confirm or revise it before a final verdict. Use for every claim from claim-extractor. Trigger keywords — classify, bucket, simplified vs wrong, claim type, technical classification.
---

# Classify Claim

## Five buckets

- **simplified-correct**: strips detail; underlying claim still holds. Keep.
- **simplified-boundary**: holds in common case, breaks in edge case. Fold break into post.
- **wrong**: flat factual error. Fix.
- **contested**: field actively debating. Hedge.
- **overclaim**: true narrowly, asserted broadly. Scope.

## Examples

These illustrate bucket choices, not completed source checks. Final classifications require the evidence workflow below.

- "Softmax turns logits into a probability distribution" → **simplified-correct** (omits calibration caveats but the core claim holds).
- "Attention is O(n²) in memory" → **simplified-boundary** (true naive; FlashAttention is O(N)).
- "Softmax produces calibrated probabilities" → **wrong** (distribution ≠ calibrated probability).
- "LLMs exhibit emergent reasoning with scale" → **contested** (Schaeffer et al. 2023 actively disputes).
- "RAG beats fine-tuning for domain knowledge" → **overclaim** (true for tail factoid recall; false for reasoning).

## Workflow

```
Initial pass (no verification result yet):
- [ ] Step 1: Read the verbatim excerpt and its source passage when needs_context is true; preserve annotations and glossary notes
- [ ] Step 2: Match the claim to a provisional bucket by definition; set verification_status to pending
- [ ] Step 3: Assign low/medium/high confidence and a one-sentence rationale; return the provisional claim for cross-reference-claim, including high-confidence and standard-material claims

Finalization pass (cross-reference-claim result supplied for this same claim):
- [ ] Step 4: Reuse the supplied verification_status, sources, and finding; do not reset pending or repeat the source check merely to finalize
- [ ] Step 5: If verification_status is verified, finalize or revise the bucket against that evidence; otherwise retain the provisional bucket as unverified and report could-not-verify
```

If the draft claim or its relevant source context changed, treat it as a new initial pass; evidence for the prior wording is not automatic verification of the revision.

## Guardrails

1. Never finalize a classification without a primary-source check (`cross-reference-claim`). A provisional `wrong` is a research hypothesis, not a proven blocker. Record `verification_status` separately from the bucket.
2. Classify `[contrarian]` claims by evidence. Preserve the annotation, but a demonstrably `wrong` claim stays `wrong`; author intent cannot turn it into `contested` or `overclaim`.
3. Classification is structural — goes on the claim object with confidence, rationale, verification status, and sources. `contested` requires primary evidence for both sides; a missing source leaves the check incomplete.
4. If the writer's glossary defines a term differently than the field, `glossary-alignment-check` ran first and flagged it — apply the writer's definition for classification.
5. Default to the more conservative classification on ties. `simplified-boundary` beats `wrong` when the claim is right "most of the time."
