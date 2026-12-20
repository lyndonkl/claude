---
name: glossary-alignment-check
description: Compares the writer’s glossary with documented field definitions before classifying technical claims. Use when reviewing a Substack draft. Flag any definition that could change the argument and leave the glossary intact.
---

# Glossary Alignment Check

## Workflow

```
Scan the draft first. Repeat for new terms found during claim extraction.
- [ ] Step 1: Identify technical terms, abbreviations and mathematical notation.
- [ ] Step 2: Grep shared-context/glossary.md for each term
- [ ] Step 3: Use the writer’s entry if present. For a term absent from a nonempty glossary, record `missing-entry` and use a documented field definition. Leave the comparison open. Never infer the writer’s definition.
- [ ] Step 4: Compare with the definition in a supplied primary source or one inspected through authorized web research. Reuse that source during claim verification.
- [ ] Step 5: For completed comparisons, report aligned, diverged-safe or diverged-risky.
```

## Three outcomes

- **aligned**: writer's definition matches field-standard. No note.
- **diverged-safe**: definitions differ but the post's argument doesn't depend on the difference. Note but don't block.
- **diverged-risky**: definitions differ AND the post's argument hinges on which definition is in force. Tier-2 note for the writer.

## Worked example

**Term**: "attention"
**Writer's glossary**: "the mechanism that lets tokens exchange information, including the residual bypass."
**Field-standard**: "the weighted sum `softmax(QK^T/√d)V`, excluding the residual."

**Status**: `diverged-risky` if post asserts "attention is O(n²)" — true under field definition, false-or-unclear under the writer's.

**Output note**: "Writer's glossary includes residual in 'attention'; field-standard excludes. Post's claim 'attention is O(n²) in memory' is true under field but misleading under writer's glossary. Consider disambiguating in-post or tightening the glossary."

## Guardrails

1. Never rewrite the glossary. Only flag.
2. Never mark `aligned` without actually checking the glossary file this run.
3. If the glossary is missing or empty, emit `no-glossary` and use the documented field definition. If a needed field definition cannot be checked, leave the comparison open. Revisit it during primary-source verification and mark any affected claim `could-not-verify` if the evidence remains unavailable.
4. When disagreement is strictly semantic (not functional), prefer `diverged-safe` over `diverged-risky` — err toward non-blocking.
5. Diverged-risky notes appear in the Glossary Alignment section of the review artifact; don't bury in claim table.
