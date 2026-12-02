---
name: hedge-detector
description: Classifies every hedge in a substacker draft as either a precision hedge (keep — "n=1 may not replicate", "I do not know") or an epistemic-weakness hedge (flag — "I think", "perhaps", "arguably", "it could be argued"). Only flags weakness hedges; suggests either a commit (remove hedge, take position) or a specific hedge (name the uncertainty). Use when a draft feels wishy-washy or when a cluster of modal verbs appears. Trigger keywords — hedging, I think, perhaps, arguably, uncertainty, weak claim, wishy-washy.
---

# Hedge Detector

## Table of Contents

- [Precision vs weakness](#precision-vs-weakness)
- [Workflow](#workflow)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

**Related skills:** Called by the Editor in the voice pass. Complements `voice-check` (which flags "I think" as a don't-list phrase when used as primary hedge). This skill does the finer classification.

## Precision vs weakness

**Precision hedge (KEEP)**: scope-naming, sample-size-caveat, specific-uncertainty.
- "I do not know" (full sentence) — writer's signature.
- "I am not claiming…" — explicit scope.
- "On my 3B-param run…" — sample caveat.
- "n=1 may not replicate."
- "I have only tested this on 3 teams."

**Epistemic-weakness hedge (FLAG)**: softens without adding information.
- "I think" (when followed by a claim).
- "Perhaps" (standalone).
- "Arguably" — deniability.
- "It could be argued" — auto-deniability.
- "Somewhat" — weakening adverb.
- "Seems" (when no sensing is happening).
- "It seems clear that" — worst-of-both-worlds.

## Workflow

```
For each hedge in the draft:
- [ ] Step 1: Detect hedge markers (modal verbs + phrase list above)
- [ ] Step 2: Classify as precision or weakness
- [ ] Step 3: For weakness, suggest up to 2 evidence-preserving alternatives; a firmer assertion requires evidence for that strength, and added specificity requires supplied facts
- [ ] Step 4: For precision, leave alone (note in the "calibrated hedges kept" count)
- [ ] Step 5: Emit the hedge audit with both lists
```

### Step 2: Classifier

A hedge is **precision** if paired with specific bounds:
- Sample size named (n=1, 3B model, last 12 weeks)
- Scope named ("in three teams I've worked with")
- Specific uncertainty named ("I have not re-derived the gradient")

Otherwise flag a candidate weakness, then inspect the surrounding evidence. A
phrase match alone does not establish that its uncertainty is disposable. When
the evidence or intended confidence is unclear, use `needs-context` and ask for
the missing support; retain the original hedge. Count only confirmed weaknesses
toward clusters passed to `slop-detector`.

### Step 3: Rewrite options

For each confirmed weakness hedge:
- **Option A (direct)**: state the same degree of certainty without empty framing. Remove a hedge entirely only when the supplied evidence warrants the stronger assertion.
- **Option B (specific)**: name the actual supplied scope or uncertainty. A three-run sweep and a loss change of 0.08 may appear only if those results were supplied; never manufacture them to make a sentence concrete.

If only one supported alternative exists, return one. If neither is supported,
return `AUTHOR INPUT NEEDED` separately from proposed prose. Record the source
passage behind any added fact. The writer picks; this method never edits the draft.

## Worked example

**Draft sentences**:
1. "I think RAG beats fine-tuning for most teams."
2. "I do not know whether this holds at 70B — my only test was on a 3B model."
3. "Arguably the attention mask is wrong."
4. "Perhaps fine-tuning is better when you have very specific stylistic requirements."

**Classification**:

| # | Hedge | Class | Rewrites |
|---|---|---|---|
| 1 | "I think" | needs-context | Ask what supports "most teams"; keep the uncertainty until evidence and scope are supplied. No invented work history. |
| 2 | "I do not know" + scope | **precision** | Keep as-is. |
| 3 | "Arguably" | needs-context | Ask which observation suggests a mask error; do not assert a confirmed error or invent an unperformed gradient check. |
| 4 | "Perhaps" + "very specific" | uncertainty retained | "Fine-tuning may be better for specific stylistic requirements." No invented model-size or testing history. |

These isolated sentences provide no supporting experimental results. They do not
justify the stronger claims or invented author experiences a rewrite could imply.

## Guardrails

1. Never flag precision hedges. They are a voice feature.
2. Never replace "I do not know" — this is the writer's signature phrase.
3. Suggest at most 2 supported rewrite options. Preserve epistemic strength, quantities, scope, attribution, and the author's actual experience; missing context is not permission to strengthen or add facts.
4. Hedge clusters (≥2 weakness hedges within 50 words) get flagged once, collectively — also surfaced to `slop-detector` signal S8.
5. Don't flag hedges in quoted text or code fences.
6. If the draft is a reflective essay openly admitting uncertainty as its subject, relax the threshold — flag only the most decorative hedges.

## Quick reference

- Input: draft.
- Output: hedge audit — confirmed weaknesses with supported rewrites, precision hedges kept, and needs-context items separately counted.
- Signal downstream: cluster count goes to `slop-detector` S8.
