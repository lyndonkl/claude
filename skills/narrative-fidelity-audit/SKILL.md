---
name: narrative-fidelity-audit
description: Audits a nonfiction draft against its source ledger. Use for a formal check of invented details, quotations, attributed thoughts, misleading order or omissions, and disclosures. Reports sourcing defects and a verdict without rewriting the draft.
---

# Narrative Fidelity Audit

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [The Bright Lines](#the-bright-lines)
- [The Interiority Provenance Ladder](#the-interiority-provenance-ladder)
- [The Three Altitudes](#the-three-altitudes)
- [Gate Verdict](#gate-verdict)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Use this method for a requested production audit. A conversational question about viewpoint or sourcing can be answered directly without running the audit, creating files or issuing a verdict. A production handoff still needs separate validation under `narrative-handoff-contract`.

## Core Principles

- Trace claims to their sources. State that the audit checks sourcing. Never call the findings independently verified, confirmed or fact-checked.
- Follow Roy Peter Clark’s principles for factual writing. Add nothing unsupported and check whether selection, condensation or reordering misleads the reader.
- Require a source pointer for every detail, including transitions and implied causes. Retain vivid details when the record supports them.
- Check what the passage implies as a whole. For example, omitting a failed trial can make several accurately reported successes seem typical.
- Recommend how to address defects. Keep the audit separate from revisions. A note on sources cannot justify an unsupported addition.

Use `narrative-fallacy-guard` for proportion and omission, `numbers-in-narrative` for quantities and `scene-construction-scam` for scene planning before drafting. Leave general publication checks to `writing-pre-publish-checklist`.

## Workflow

Copy this checklist and track your progress:

```
Narrative Fidelity Audit:
- [ ] Step 1: Establish the audit basis and the vocabulary contract
- [ ] Step 2: Bright-line refusal sweep
- [ ] Step 3: Interiority provenance tagging + over-hedging counter-check
- [ ] Step 4: Fabrication red-flag scan
- [ ] Step 5: Three-altitude "How do you know?" pass
- [ ] Step 6: Subtraction-set review and note on sources
```

**Step 1: Establish the audit basis and the vocabulary contract**

Use the ledger from `narrative-evidence-ledger`. That method checks the specificity of source pointers, circular citations, dates, interests and attribution for the intended audience. If the ledger or integrity checks are missing, stop the audit and obtain them first. Run the ledger method only within the authorized scope.

For each claim, require a pointer, evidence class, source interest, date and circular-citation result. Missing information requires RETURN TO RESEARCH. A circular citation is BLOCKED. State the limits of this sourcing review in the report header.

**Step 2: Bright-line refusal sweep**

Step 2.1: Read [The Bright Lines](#the-bright-lines) below. Sweep the draft for each one and record every breach with a line reference.

Step 2.2. For each breach, recommend one [disposition](resources/bright-lines.md). DELETE removes the claim. DOWNGRADE limits it to what the record supports. DECLARE acknowledges the gap in the body. RESEARCH identifies a specific reporting question. Flagging an unsupported passage for later review leaves the breach unresolved.

Step 2.3. Reject any [higher-truth rationalization](resources/bright-lines.md#the-higher-truth-rationalization). A likely event or emotionally plausible detail still needs a source.

**Step 3: Interiority provenance tagging + over-hedging counter-check**

Step 3.1: Find every sentence attributing a thought, feeling, belief, motive, worry, intention, or realization to a real person — and every sentence attributing intent to a system ("the market realized", "Intel decided", "the protocol wanted", "the codebase assumed"). Tag each [A], [B], [C], or [D] using [The Interiority Provenance Ladder](#the-interiority-provenance-ladder).

Step 3.2: **A nonzero [D] count blocks publication.** Report the count as a number. For each [D], recommend deletion, conversion to sourced observable behaviour, or conversion to sourced attributed speech. The separate repair step applies it; this audit does not claim it was repaired until the changed draft is rechecked.

Step 3.3. Recheck all [A] and [B] tags for unnecessary hedges. An email can establish that its author disputed a number that night. Whether the number was actually wrong requires other evidence. State the documented act directly and preserve the uncertainty about the number.

Step 3.4. If more than roughly a quarter of sentences in a passage require explicit attribution or hedging, return it to research. Keep necessary attributions. The one-in-four threshold is a local default.

**Step 4: Fabrication red-flag scan**

Run all twelve [fabrication red-flag checks](resources/audit-passes.md#fabrication-red-flag-scan). Trace each hit to its source. Pay particular attention to these five cases.

- A quotation that states the writer’s conclusion unusually well.
- A transition that attributes a new belief or mood to a group.
- A closing detail that repeats the opening or completes a tidy sequence.
- A causal phrase connecting two separately sourced facts.
- A memorable detail that first appears in the draft.

Report how many flagged details had sources and were retained, how many were removed in a checked revision and how many still lack support. A flag calls for inspection. The evidence determines the finding.

**Step 5: Three-altitude "How do you know?" pass**

Read the draft against the ledger without relying on the writer’s rationale. Run all applicable questions from [The Three Altitudes](#the-three-altitudes). Return a defect list. Keep edits separate.

Record the draft identifier, sentence, paragraph and passage ranges, question IDs, evidence and results (defect, no defect found or unassessed). A complete audit can find zero defects. Identify and complete any skipped checks. If evidence is unavailable, report what is missing.

Separate earlier defects from unresolved ones. After a revision, recheck changed text, adjacent claims, proportions and omissions before clearing it.

**Step 6: Subtraction-set review and note on sources**

Step 6.1. Review all cuts together in the subtraction log. Include omitted contradictory observations, dissenting sources, failed attempts and periods with different results. Look for a pattern even where each cut has a plausible reason.

Step 6.2: Run the proportion test and the omission check from [resources/audit-passes.md](resources/audit-passes.md#proportion-and-omission). Ask: does the remaining text imply a different frequency, magnitude, or balance than the full record? List the corpus items appearing nowhere in the draft and state why for each.

Step 6.3: Generate the note on sources **from the deviation log**, following [resources/disclosure-and-reporting.md](resources/disclosure-and-reporting.md). Never write it in advance. Run the inversion check: did a promised disclosure license a prohibited invention or unsupported claim? Block that misuse. Planning a permitted anonymization or clearly anchored reordering before drafting is not itself a breach; the final note must describe what was actually done and preserve every bright line.

Step 6.4: Emit the [Gate Verdict](#gate-verdict).

Validate the audit itself using [resources/evaluators/rubric_narrative_fidelity_audit.json](resources/evaluators/rubric_narrative_fidelity_audit.json). **Minimum standard**: average score >= 3.5.

## The Bright Lines

Record a breach for each violation. See [examples and remedies](resources/bright-lines.md).

| # | Refuse to | Audit standard |
|---|---|---|
| 1 | Put quotation marks around any string not verbatim in a recording, transcript, or contemporaneous written record | Remembered speech is rendered without quote marks and marked as remembered |
| 2 | State a thought, feeling, motive or realization as fact without a sourced statement | Attribute a person’s account and distinguish documented organizational decisions from claims of collective intent. |
| 3 | Present a composite person, firm, incident or scene as singular | Use appropriate anonymization while keeping distinct subjects separate. |
| 4 | Change the duration of events or merge separate events into one scene | Summary can shorten the telling. Preserve actual elapsed time and sequence. |
| 5 | Invent weather, light, sound, clothing, gesture, surroundings or sensation | Check each particular against the record. |
| 6 | Add numerical precision | “About a third” cannot establish 33.4%. See `numbers-in-narrative`. |
| 7 | Assert causation above the graded evidence level, or call an outcome inevitable when no contemporaneous source did | See the causal grade table in [resources/audit-passes.md](resources/audit-passes.md#causal-grades) |
| 8 | Attribute knowledge to someone before the information was available | Compare the date of the action with the earliest date the person could have known. |
| 9 | Resolve a documented source conflict silently by picking one value | Both values, both sources, one sentence |
| 10 | Imply unsupported precision in date or location | A record that specifies only spring cannot establish a Tuesday in April. |
| 11 | Cite a prior draft, note or summary from the workflow as a source | Check where each pointer resolves. |
| 12 | Present source tracing as independent verification | State what claim is sourced and how. |
| 13 | Use a generic disclaimer to excuse changes | Describe only permitted deviations documented in the log. |
| 14 | Accept a higher-truth argument | Plausibility and emotional impact supply no evidence. |

## The Interiority Provenance Ladder

These four tags describe the basis for attributing an inner state. Use them during drafting and again during the audit. They are a local convention, separate from the ledger’s source classes and the R1–R4 ladder of abstraction.

| Tag | Evidence | Person example | System example | Permitted grammar |
|---|---|---|---|---|
| **[A]** | The person stated the thought in a record or on the record later | A diary records a worry that night | A filing states the board’s strategy | Cite the statement directly. Mark later recollection as memory. Avoid added hedges. |
| **[B]** | A contemporaneous record establishes an act | A dated resignation letter | A reverted setting or halted production line | Consider another possible reading first. State the documented act directly. A resignation alone cannot establish disillusionment. |
| **[C]** | Behavioral inference or a third party’s stated belief | A deputy believed a decision had been made | Observed pattern of choices across many participants | Attribute the inference explicitly. Distinguish an aggregate pattern from individual intent. Use sparingly. |
| **[D]** | No support for the attributed state | A supposed private realization with no source | A market given an intention | Reject even when the person has died or the scene depends on the claim. |

When the record has no [A] or [B] for a required realization beat, pick one of five substitutes:

- **Behavioural turn** — narrate the documented change in action. The strategy reversed. The hiring stopped. The parameter was halved.
- **Artefact pivot** — an object dated to the moment: the revised deck, the deleted section, the new metric in the next board pack.
- **Attributed witness** — someone on the record says they saw the change.
- **Deferred revelation** — identify what the reader can infer later without claiming the subject reached that conclusion.
- **Named absence** — "No one recorded when the decision was made. By March it had been."

Check each proposed substitute against a source. If removing unsupported details leaves no identifiable event, return the missing evidence as a reporting question.

## The Three Altitudes

Use the numbered [full question set](resources/audit-passes.md#the-three-altitudes-in-full) for the coverage record.

- **Sentence, 1–8.** Identify stated and implied claims, the supporting pointers and the source of the writer’s knowledge. Check attribution, precision, alternative readings and the evidence available to answer a challenge. Match causal wording to the grade.
- **Paragraph, 9–12.** Determine what readers may infer from the ordering. Check transitions for undocumented changes and ask whether the sources support the apparent turn.
- **Passage, 13–18.** Check fairness, omissions, typicality and categories applied retrospectively. Look for two comparable actors who took similar actions with different results. If examples are unavailable, report that limit. Consider the strongest explanation based on the participants’ choices and explain whether the evidence supports it.

## Gate Verdict

Emit these fields verbatim. No field may be omitted.

```
BRIGHT-LINE BREACHES: n   (must be 0 to clear)
INTERIORITY [D]-COUNT: n  (must be 0 to clear)
UNRESOLVED POINTERS / CIRCULAR CITATIONS: n  (must be 0 to clear)
RED-FLAG HITS WITHOUT POINTERS: n
THREE-ALTITUDE COVERAGE: <complete | incomplete> — <record of ranges, questions, evidence and results>
PASSAGE-LEVEL DEFECTS FOUND: n  (0 is valid with complete coverage)
UNRESOLVED DEFECTS: sentence n / paragraph n / passage n
SUBTRACTION SET VERDICT: <pattern found | no pattern | log absent>
HEDGE LOAD: <under budget | over budget -> passage is under-reported>
NOTE ON SOURCES: <generated from deviation log | not generated>
INVERSION CHECK: <pass | fail — disclosure used to license a prohibited deviation>
VERDICT: BLOCKED | RETURN TO RESEARCH | CLEARED AS SOURCED
```

Apply the [report template](resources/disclosure-and-reporting.md#gate-report-template) in this order.

1. **BLOCKED** for an unresolved bright-line breach, nonzero [D] count, circular citation, failed inversion check or pending required human decision.
2. **RETURN TO RESEARCH** if no blocking breach remains but a pointer, applicable check, subtraction log, omission or proportion justification, or other evidence is missing. Also return for excessive hedging or two or more empty structural slots. Specify what is needed.
3. **CLEARED AS SOURCED** only after complete coverage, every claim traced to an external source, a sources note based on actual deviations, all other checks passed and no unresolved defect or decision. Zero defects is valid.

## Guardrails

- Disclose any permitted inference or reconstruction in a structural slot within two sentences of the claim, in the same typographic style. Mark the disclosure as required. An endnote alone is insufficient.
- Require a written justification for an apparent imbalance. Compare the account with the full record before recommending a change.
- Keep an aggregate distinct from a real individual. Do not add a name, place, date or personal choice to a statistical example.
- Flag adversarial roles involving named people or active institutions and any right-of-reply gaps for human decision. Withhold clearance while a required decision is pending.
- When the evidence cannot support the structure, recommend more reporting or a revised plan. Retain necessary qualifications.

## Quick Reference

**Key resources:**
- **[resources/bright-lines.md](resources/bright-lines.md)**: the fourteen refusals with bad/good pairs across post-mortem, market history, biography, supply chain and science writing; the higher-truth phrase catalogue; the breach disposition table; composite and aggregate discipline; chronology rules
- **[resources/audit-passes.md](resources/audit-passes.md)**: fabrication red-flag scan, evidence-class to attribution-grammar decision table, causal grade table with permitted verbs, chronology audit, proportion and omission audit, subtraction log format. Quantitative fidelity is handed off to `numbers-in-narrative`
- **[resources/disclosure-and-reporting.md](resources/disclosure-and-reporting.md)**: note-on-sources generator, deviation register, inversion check, gate report template, worked examples
- **[resources/evaluators/rubric_narrative_fidelity_audit.json](resources/evaluators/rubric_narrative_fidelity_audit.json)**: quality scoring

**Inputs required:**
- The draft under audit
- The source ledger produced by `narrative-evidence-ledger`: claims with pointers granular enough to re-find, each source annotated with date *and* interest, and the circular-citation check already run
- The subtraction log, if one was kept (its absence is itself a finding)
- Register and domain, so the ledger's ported attribution forms can be checked against the prose

**Outputs produced:**
- Bright-line breach list with dispositions
- Interiority tag map with [D] count
- Red-flag hit list with sourced, removed and unresolved counts
- Three-altitude defect list, separated by altitude
- Subtraction-set verdict and omission check
- Note on sources generated from the deviation log
- Gate verdict block
