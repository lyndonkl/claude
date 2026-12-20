---
name: mcphee-structure-derivation
description: Finds a structure for researched nonfiction using John McPhee’s method of sorting source notes by time and topic. Use to compare arrangements, plan flashbacks, or check what readers could infer from neighboring details.
---

# McPhee Structure Derivation

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [The Dual Sort and Its Resolution](#the-dual-sort-and-its-resolution)
- [Shape Catalog](#shape-catalog)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Start with the form decision from `narrative-form-triage`. If the verdict is DO NOT NARRATE, keep its selected non-narrative grouping and use `writing-structure-planner` to diagram it. Otherwise, compare arrangements here before giving the planner the chosen shape and its components. Leave revision and publication checks to `writing-revision` and `writing-pre-publish-checklist` when requested.

## Core Principles

- Read the material before naming a structure. Give each piece of evidence a short topic code, date if known and source reference.
- Compare chronological and thematic order. Prefer chronology unless a departure clarifies a comparison or answers a question at a more useful moment.
- Check the inference a reader might draw from adjacent details. Keep the pairing only if the sources support that inference.
- Identify the shape and test whether the reader can follow it without repeated explanations. If the sources support only independent findings, report that result.

## Workflow

Copy this checklist and track your progress:

```
McPhee Structure Derivation Progress:
- [ ] Step 1: Cold read, then code the corpus onto cards
- [ ] Step 2: Sort twice and log every disagreement
- [ ] Step 3: Resolve each disagreement toward chronology
- [ ] Step 4: Test candidate juxtapositions against the footnote gate
- [ ] Step 5: Name the shape, then run the invisibility test
- [ ] Step 6: Prepare components for handoff and reserve the opening for last
```

**Step 1: Cold read, then code the corpus onto cards**

Step 1.1. Read the full material once without notes or codes. Record completion of that pass only.

Step 1.2. On the second pass, assign each piece of evidence a short topic code such as `SMELTER-Q3`, `RETRY-STORM` or `TARIFF-88`. A section heading like `BACKGROUND` would group unrelated details before you have compared them.

Step 1.3. Give each card one code, a one-line summary, date or period, source reference and typicality label (median, tail or unique) relative to the material. Keep undated cards separate until their dates can be established.

See [resources/coding-pass.md](resources/coding-pass.md) for the card schema, the code-quality tests, a worked corpus, and the discarded-card log format.

**Step 2: Sort twice and log every disagreement**

Step 2.1: Sort A - strict chronology. Order every card by its date. No thematic grouping allowed, even where it obviously helps. Write the resulting sequence of codes down.

Step 2.2: Sort B - strict theme. Group every card by topic, ignoring dates entirely. Write that sequence down too.

Step 2.3. Log every material change in a card’s position between the two sequences. If the orders agree, show both sequences and record why. Never invent a disagreement.

**Step 3: Resolve each disagreement toward chronology**

Step 3.1: Walk the log row by row using [The Dual Sort and Its Resolution](#the-dual-sort-and-its-resolution). Default resolution is chronology.

Step 3.2. For each proposed flashback, name the question it answers and the dated card where the reader returns to the main sequence. Reject a flashback if either is missing. Use the table below for comparisons across periods.

Step 3.3: Maintain the discarded-card log with two separate columns: cards that did not support the emerging shape, and cards that contradicted it. The first column may be pruned. The second column must appear in the body of the finished piece.

**Step 4: Test candidate juxtapositions against the footnote gate**

Step 4.1: Identify candidates: which two non-adjacent cards, placed side by side, generate an inference you currently have to assert in a sentence?

Step 4.2. State the inference in the margin and identify the source that could support it in a footnote. Discard any pairing whose implication goes beyond that evidence.

Step 4.3. Place the second card where it changes the interpretation of the first. Limit these pairs to roughly one per major section as a local default.

See [resources/juxtaposition-discipline.md](resources/juxtaposition-discipline.md) for the gate, worked passes and failures, and the adjacency-as-causation cases.

**Step 5: Name the shape, then run the invisibility test**

Step 5.1. Diagram the resolved sequence. Choose a name from the [Shape Catalog](#shape-catalog) and state which cards support that choice. If no shape fits, revisit the sorts or explain what is missing.

Step 5.2. Invisibility test. Check whether a reader would remember the outline more readily than the events. Flag repeated announcements of sections for removal. Preserve dates, locations and transitions needed to follow the piece.

Step 5.3: Write the shape contract: shape name, runner-up shape, why the runner-up lost, the flashbacks and their re-entry points, the surviving juxtapositions, and the contradicting-card list. The contract is immutable inside a draft. Changing shapes mid-draft requires an explicit logged restart.

**Step 6. Prepare components for handoff**

Step 6.1. Group the cards for each component. In a planning-only role, stop at these notes and the handoff. Leave all drafting to the writer.

Step 6.2. Only if the caller and role explicitly authorize drafting, write one component at a time from its own cards. Write the opening (lede) last, once the components exist.

Step 6.3. Supply the shape, component groups and contract to `writing-structure-planner` for diagramming, placement of memorable details and pacing. Observe the caller’s limits on output and delegation.

Validate using [resources/evaluators/rubric_mcphee_structure_derivation.json](resources/evaluators/rubric_mcphee_structure_derivation.json). **Minimum standard**: Average score >= 3.5.

## The Dual Sort and Its Resolution

Use chronology by default. Document the reason for each departure and supply the evidence listed below.

| Disagreement pattern | Concrete instance | Resolve to | Required artifact |
|---|---|---|---|
| A theme collects events months or years apart with no causal dependency between them | Three port strikes in 1971, 1978 and 1984 that a theme sort files together as "labor disruption" | Chronology | None. Cards stay in date order. |
| A later card is unintelligible without an earlier one that chronology puts far behind it | A 1994 retry-storm outage that only makes sense given a 1989 client-library default | Chronology, with the earlier card promoted as a short dated inset inside the later section | One sentence naming the inset and its date |
| The comparison across periods explains the finding | The same assay in 1957 and 2003 yields opposite conclusions | Theme in a dual or triple profile | Name the common basis of comparison in one noun phrase |
| The origin material precedes the reader's live interest by years | A protocol's 1996 design meetings versus the 2011 adoption fight the piece is actually about | Chronology beginning late, with one flashback | The named dated re-entry point |
| Two independent problems have separate evidence | A supply chain faces rising costs and political instability | Braid the timelines or split the piece | Record any problem set aside and the reason |
| Cards are independent findings with no causal chain at all | Six unrelated audit findings sharing only a fiscal year | Neither sort yields narrative | Terminal output: "no derivable narrative shape." Hand to `narrative-form-triage`, which owns the DO NOT NARRATE verdict and picks taxonomy versus chronicle, then to `writing-structure-planner` to diagram the grouped form |

Review the disagreement log in both directions. If themed sections obscure which event came first, restore dates and sequence. If a strictly chronological list hides the comparison, bring the relevant cases together and identify their periods.

## Shape Catalog

Name the resolved sequence as one of these. Full descriptions, diagrams and emergence tests live in [resources/shape-catalog.md](resources/shape-catalog.md).

| Shape | Emerges when the sorts show | Person protagonist | System protagonist |
|---|---|---|---|
| Linear | Chronology and theme mostly agree | A career told forward | A standard's revisions in release order |
| Circular | One card is both the strongest entry and the natural close | Open and close on the same hospital shift | Open and close on the same dated shutdown |
| Spiral | The same window revisited at widening radius | One decision, then the family, then the town | One plant, then the firm, then the industry |
| Dual profile | Two card sets on one denominator, meaning in the contrast | Two chemists, one problem | Two ports, one shipping lane |
| Triple profile | Three sets on one common denominator | Three surgeons, one procedure | Three outages, one dependency |
| Geographic traverse | Cards order naturally along a route or physical path | A walk along a fault line | Ore to smelter to cell to pack |
| Braided | Two or three timelines advancing in parallel, cross-cutting | Two rivals, interleaved years | Regulation and market price, interleaved |

These seven labels are working terms for this method. McPhee described and drew several arrangements. The selection here is an adaptation. Sorting can be done with physical cards or a list of coded records.

## Guardrails

- Keep evidence of the initial reading, both written sequences and the disagreement log.
- Require a source for every card. Reconsider the proposed structure if the record cannot support a necessary event.
- For a system, distinguish a dated event such as a filing, price change or failed test from a summary of a period. Name the people responsible for decisions where the sources permit it.
- Record the implied claim for each deliberate juxtaposition. Two nearby events alone cannot establish a causal link.
- Preserve contradicting cards in the body plan and document how they affect your confidence. If several explanations remain credible, keep those alternatives visible.
- Return a named shape or an explicit finding that no shape fits. Changing an agreed shape requires a logged restart.

## Quick Reference

**Key resources:**
- **[resources/coding-pass.md](resources/coding-pass.md)**: card schema, code-quality tests, a fully worked corpus from cold read to named shape, disagreement log and discarded-card log formats
- **[resources/shape-catalog.md](resources/shape-catalog.md)**: seven shapes with emergence tests, diagrams, person and system variants, and each shape's failure signature
- **[resources/juxtaposition-discipline.md](resources/juxtaposition-discipline.md)**: the state-and-footnote gate, passing and failing worked pairs, revision-versus-echo ordering, adjacency-as-causation cases
- **[resources/evaluators/rubric_mcphee_structure_derivation.json](resources/evaluators/rubric_mcphee_structure_derivation.json)**: quality scoring

**Inputs required:**
- A researched corpus with sources attached (notes, transcripts, documents, logs, datasets, extracted claims)
- Dates or date ranges for as much of the material as the record supports
- Any known audience constraint (obligated reader, voluntary reader, length limit)

**Outputs produced:**
- A coded card set with provenance and typicality labels
- Sort A (chronology), Sort B (theme), and the disagreement log
- Resolutions, with re-entry points named for every flashback
- Surviving juxtapositions with their written-out inferences
- A named shape and a shape contract, or an explicit "no derivable shape" finding
- Component card piles ready for `writing-structure-planner`
