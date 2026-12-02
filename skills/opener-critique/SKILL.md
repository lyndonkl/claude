---
name: opener-critique
description: Evaluates the first 1-3 sentences of a substacker draft against the writer's signature opener patterns — confession / "I hadn't done X" / reframe / small concrete admission. Classifies confession, reframe, admission, puzzle, epistolary, news-hook, or generic opener and flags news-hook/generic as tier-1. The opener sets the voice contract for the essay. Use on every draft. Trigger keywords — opener, hook, first sentence, opening, confession opener, news hook, generic opener.
---

# Opener Critique

## Table of Contents

- [Classifier](#classifier)
- [Workflow](#workflow)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

**Related skills:** Called by Editor in structural pass. Sets tone contract; downstream skills (`voice-check`, `slop-detector` S1) can reference its classification.

## Classifier

| Class | Markers | Voice verdict |
|---|---|---|
| **confession** | `I hadn't`, `I used to think`, `I did not know`, `Until last week`, `I spent three hours`, `I was wrong about` | PASS |
| **reframe** | Makes the draft's existing decision or tension explicit without a generic preamble; `X is commonly called Y — actually Z` when supported | PASS |
| **admission** | `I substitute learning for doing`, `I have been meaning to`, `I have opinions about X — the kind that feel like knowledge` | PASS |
| **puzzle** | A concrete question or contradiction grounded in the supplied text; biological/systems cold opens are one form | PASS |
| **epistolary** | `Dear friend`, `Dear reader`, second-person address to a specific imagined reader | PASS (rare but valid) |
| **news-hook** | `GPT-5 launched`, `Last week OpenAI`, `With the release of X`, reacting to an external event | **FLAG tier-1** |
| **generic-opener** | `AI is transforming`, `In a world where`, `In today's fast-paced`, `As we enter a new era` | **FLAG tier-1** |

## Workflow

```
Evaluate opener:
- [ ] Step 1: Extract first 1-3 sentences
- [ ] Step 2: Match against classifier marker lists
- [ ] Step 3: Assign class
- [ ] Step 4: Write one-line justification
- [ ] Step 5: If news-hook or generic-opener, offer up to 2 evidence-preserving rewrites: use confession/admission only when the supplied author facts support it; otherwise use a reframe or puzzle
```

## Worked example

**Draft opener** (bad): "In today's rapidly evolving AI landscape, teams face a critical choice between RAG and fine-tuning for domain knowledge."

**Classification**: generic-opener. Tier-1.

**Rewrites using only the supplied claim**:
- (a) "For teams working with domain knowledge, the choice is RAG or fine-tuning."
- (b) "RAG or fine-tuning: which should a team choose for its domain knowledge?"

No author experience was supplied, so neither option invents one. A confession would require the writer to supply a real experience; any request for that information is labeled `AUTHOR INPUT NEEDED`, outside the proposed prose.

**Draft opener** (good): "I spent a week re-prompting a customer-service agent before I realised the agent was the wrong unit of analysis."

**Classification**: confession (`I spent`, `I realised`). PASS.

**Draft opener** (puzzle — valid): "Your immune system can recognize roughly ten trillion distinct molecular threats. It does this with a genome that contains fewer than twenty thousand protein-coding genes. The math should not work."

**Classification**: puzzle. PASS.

## Guardrails

1. Critique the first 3 sentences only. If the writer's opener is 1 sentence, use that alone; any separate author-supplied facts support suggestions, not a broader review.
2. Never rewrite the opener beyond 2 suggested options, each ≤2 sentences.
3. News-hook and generic-opener are automatic tier-1. Never soften.
4. If the opener is borderline (e.g., an admission that's ALMOST generic), default to PASS and note as candidate for Editor's drift review.
5. Series-log posts often open with the scoreboard or a direct match reference — that's admission-adjacent, accept.
6. Epistolary register is valid but RARE. Flag if the writer uses it more than 1 in 10 posts.
7. Preserve the supplied facts, uncertainty, actors, dates, and durations. Never invent personal history to satisfy a voice pattern. Cite the supplied passage behind a fact-bearing rewrite; mark any author-input question or placeholder as incomplete, never ready-to-use prose.
8. The caller's advisory-only boundary still applies: when proposed rewrites are not authorized, return the classification, issue, and suggested direction without replacement prose.

## Quick reference

- Input: first 3 sentences of draft; optional author-supplied experience with its source passage. Do not infer biography from a generic opener.
- Output: classification + verdict (PASS / FLAG tier-1) + rewrites if flagged.
- Seven classes: confession, reframe, admission, puzzle, epistolary (all pass); news-hook, generic-opener (flag).
