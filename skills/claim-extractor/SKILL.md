---
name: claim-extractor
description: Extracts atomic technical claims from a substacker essay draft, converting flowing intuition-first prose into a numbered list where each item is a statement that could in principle be verified or falsified. Skips non-technical sections (personal anecdote, motivation, call-to-action). Use when the Technical Reviewer starts a per-draft review. Trigger keywords — extract claims, atomic claims, technical claim list, fact-check prep.
---

# Claim Extractor

## Workflow

```
Per draft:
- [ ] Step 1: Segment draft by heading / section
- [ ] Step 2: Within each section, split by sentence
- [ ] Step 3: Flag sentences containing technical claims:
    - Math symbols / formulas
    - Named systems, components, algorithms
    - Quantitative assertions
    - Universal quantifiers ("always", "never", "all models")
    - Named papers / results
- [ ] Step 4: Coalesce adjacent claim sentences that argue the same thing into one claim
- [ ] Step 5: Output numbered list: {id, excerpt (verbatim, ≤200 chars), location, annotations, needs_context}
```

## Non-claim content (skip)

- Personal anecdotes without technical assertion
- Motivation / framing
- Calls to action
- Closing maxims (unless they assert a technical fact)

## Worked example

Draft paragraph (displayed as a quotation here only for illustration):
> Attention is O(n²). This is why context windows are expensive. Each token looks at every other token, and the matrix is n-by-n.

Extraction:
1. "Attention is O(n²)." [§2 ¶1 sentence 1]
2. "This is why context windows are expensive." [§2 ¶1 sentence 2; `needs_context: true` — "This" refers to sentence 1]
3. "Each token looks at every other token, and the matrix is n-by-n." [§2 ¶1 sentence 3]

All excerpts are exact substrings of the draft. No annotations are present in this example; `annotations: []`. The first and third excerpts have `needs_context: false`. An explanation or correction belongs in the later review, never inside the quoted excerpt.

## Guardrails

1. Never paraphrase, repair, or add qualifications inside an excerpt. Preserve the writer's hedges and attribution.
2. Excerpts are contiguous verbatim spans of at most 200 characters. If the limit or a reference such as "this" prevents a self-contained claim, set `needs_context: true` and give the precise source location; the classifier must read that passage before deciding. Do not silently drop a material qualifier.
3. Coalesce adjacent claims only if they argue the same thing and the combined excerpt remains verbatim within the limit.
4. Preserve `[contrarian]` in `annotations` as author intent. It grants no exemption from evidence checks and cannot downgrade a factual error.
5. Don't extract claims from code blocks or quoted text.
