---
name: analogy-weight-check
description: Checks how an analogy explains a mechanism in a Substack draft. Use during structural review to assess the mapping, reuse and fit with the writer’s profile. Distinguishes explanatory analogies from metaphors used for voice or imagery.
---

# Analogy Weight Check

## Table of Contents

- [Mechanical-weight test](#mechanical-weight-test)
- [Workflow](#workflow)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

**Related skills:** Called by Editor in structural pass (since analogy decisions affect paragraph structure). Reads `shared-context/analogy-catalog.md` for novelty.

## Mechanical-weight test

First identify the purpose of the comparison in context.

- **Style only.** An image may convey a narrator’s attitude, evoke a sensation or recall an earlier scene. Describe that effect and flag any unsupported factual implication. Exclude these images from technical verdicts and decorative counts.
- **Explanation.** Identify the relationship the analogy claims to explain. Remove the comparison mentally. If the reader loses a useful, accurate mapping, mark it `carries-weight`. If the explanation works just as well without it or the mapping is absent, mark it `decorative`. If the mapping is false or unverified, report the error or missing evidence separately. Withhold the technical verdict and exclude that comparison from decorative counts. Losing a sentence alone does not demonstrate explanatory value.
- **Both.** Rate the explanation as above. Separately identify what the writer would lose by cutting the image. An accurate image can remain for its effect on voice even if its explanatory role is redundant.

## Workflow

```
For each explanatory analogy in the draft:
- [ ] Step 1: Identify the analogy (source + target)
- [ ] Step 2: Mechanical-weight test — simulate removing it; does the explanation degrade?
- [ ] Step 3: Check analogy-catalog.md for reuse
- [ ] Step 4: Check the source domain against the actual voice profile
- [ ] Step 5: For assessable comparisons, report carries-weight or decorative. Add reused-from-catalog or wrong-domain when supported. Record factual errors and evidence gaps separately.
```

If the catalog or profile is missing, identify which checks are unavailable. Do not infer novelty or a domain preference. Apply any stricter input requirements of the calling reviewer. The examples below assume a catalog with no matches and a profile that prefers biology, then organizations, then sports, and disfavors physics and military analogies.

## Worked example

**Draft excerpt**:
> A KV cache is like a library's card catalog — it lets you find things. Under the hood, it stores key and value projections for each past token, so when a new token arrives, attention can index back without recomputing.
>
> Attention is also like a room full of people trying to hear each other.

**Analogies**:

1. **"KV cache like a library card catalog"**
   - Remove test: "A KV cache stores key and value projections for each past token, so when a new token arrives, attention can index back without recomputing." Still works and is arguably clearer.
   - Verdict: **decorative**. Catalog check: not in analogy-catalog. Domain: neutral (everyday).
   - Suggestion: cut the simile. An eviction mechanism was not supplied, so do not add fixed drawers or evicted cards as though the described cache implements that policy. Ask for the actual memory policy before proposing that mapping.

2. **"Attention is also like a room full of people trying to hear each other"**
   - Remove test: what remains? "Attention is also…" — the sentence collapses; no mechanism.
   - Verdict: **decorative** AND un-mapped (no component-to-component mapping in the draft).
   - Suggestion: cut entirely or replace with a framing that carries weight.

**Overall**: 2 decorative analogies in one excerpt. Flag the individual tier-2 issues; the three-analogy pattern threshold is not met.

**When to withhold a verdict.** Suppose the text says the cache discards its oldest entry whenever a new one arrives, like a full row of lockers emptied in turn. If the documented cache grows without evicting entries, the comparison gives a false rule. Report that discrepancy. If the policy is missing, ask what it is. Neither case adds a decorative count.

## Guardrails

1. Check the surrounding two or three sentences before deciding. An explanation may supply the mapping just after the comparison. Verify that it is accurate and helps the reader.
2. For a suggestion from Intuition Builder, compare the mapping and its limits with the actual draft and supporting facts. Apply the same test as for any other analogy.
3. Reused analogies from the catalog are not failures; they're a feature of recurring analogies the writer owns (e.g., "from first principles" is a recurring frame). Flag softly.
4. When the profile disfavors physics or military analogies, flag domain fit separately and consider deliberate irony or an explicit override. A disfavored domain alone never warrants tier 1.
5. Explain the issue and leave the wording to the writer. If asked for a rewrite and the role permits it, limit each suggestion to two sentences.
6. A decorative analogy in isolation is tier-2. Three+ decorative analogies in a single draft = pattern flag, still tier-2 but surfaced in summary.
7. A proposed mapping must preserve the target's documented mechanism. Do not add eviction, routing, causal behavior, or other technical properties to make an analogy work. Name missing target facts or return a weaker analogy rather than inventing them.

## Quick reference

- Explanatory verdicts: carries-weight | decorative | reused-from-catalog | wrong-domain.
- Cluster rule: >2 decorative = pattern flag.
- Reads analogy-catalog.md; does not write (that's `update-analogy-catalog`).
