---
name: narrative-arc-mapping
description: Tests a researched nonfiction story against John Truby’s 22 steps. Use for a sourced beat map after narrative-form-triage confirms a story narrative. Returns supporting evidence, gaps, changes of plan and a scene outline without drafting prose.
---

# Narrative Arc Mapping

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [Step-Fit Triage](#step-fit-triage)
- [The Empty-Slot Decision Table](#the-empty-slot-decision-table)
- [Story-Movement Shapes](#story-movement-shapes)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Run only after `narrative-form-triage` confirms STORY NARRATIVE. Use `research-claim-map` to assemble claims, `deliberation-debate-red-teaming` for rival arcs, and `narrative-opposition-web` to verify opponents. Use `causal-inference-root-cause` for causal analysis. If the material supports no arc, return that decision for `writing-structure-planner`. Leave scene construction to `scene-construction-scam` in a separate drafting task.

## Core Principles

- Assess each step independently. Record missing evidence. Review the sources if all 22 steps fit, and report the result even if all are supported.
- Reordering scenes changes when the reader learns something. Keep the dates of the events and the participants’ knowledge intact.
- Work backward from the outcome to identify possible starting weaknesses. Check each against a source available before the outcome.
- Show the moral argument through the consequences of choices where the evidence supports it. See [the three permitted positions for explicit moral language](resources/slot-warrants.md).
- A revelation matters when someone changes a goal, motive or plan. Explain what changed. A description of how someone felt cannot establish that change by itself.
- Stop at a scene outline (the scene weave). Give each scene one tagged line and the required construction fields.

## Workflow

Copy this checklist and track your progress:

```
Narrative Arc Mapping Progress:
- [ ] Step 1: Declare subject level, corpus, and selection rule
- [ ] Step 2: Derive endpoint-first, gate every weakness on a contemporaneous source
- [ ] Step 3: Find the designing principle (four gates) and the rival arcs
- [ ] Step 4: Triage all 22 steps; warrant every PRESENT slot
- [ ] Step 5: Resolve empty slots; choose movement shape
- [ ] Step 6: Build moral spine and revelation sequence; emit tagged scene weave; STOP
```

**Step 1: Declare subject level, corpus, and selection rule**

Step 1.1. Identify the protagonist as a PERSON, NAMED ORGANIZATION or SYSTEM. Keep the subject consistent. A standards committee can vote to change a protocol. Attribute the vote to the committee even if the protocol is the subject of the piece.

Step 1.2. Record source type, date and interest (promotional, adversarial, regulatory, disinterested or unknown). Distinguish primary and secondary accounts, and mark which were contemporaneous or retrospective. An early analyst note may still reflect a sponsor’s interests. A documented mechanism requires more than a secondary retrospective account.

Step 1.3: Write the corpus selection rule in one sentence: "This corpus consists of X that survived / were written about / left logs / are still listed." If you cannot state it, you do not know what your evidence is a sample of.

**Step 2: Derive endpoint-first**

Step 2.1. State what the reader should understand by the end. Check separately for PSYCHOLOGICAL self-revelation (what the subject learns about effects on themselves) and MORAL self-revelation (effects on others). If only one is supported, say so.

Step 2.2. For each supported realization, propose a starting weakness. Check that a source dated before the outcome identifies it. Mark a weakness supported only by later commentary INFERRED.

Step 2.3. Distinguish NEED (internal and initially unrecognized), PROBLEM (the difficulty that follows from the weakness) and DESIRE (the visible goal). Specify when readers could tell whether the person reached the goal. If that moment is unclear, refine the description of the desire.

Step 2.4: Run the confusion check. If need and desire use the same verb, you have collapsed them.

See [resources/slot-warrants.md](resources/slot-warrants.md) for the hindsight-determinism procedure and the system-protagonist translation table.

**Step 3: Find the designing principle**

Step 3.1: Write the premise line (one sentence: the event that starts it, the subject, the outcome). Then draft 4-6 one-line candidate designing principles, each starting with a process verb: trace, force, use, show, follow, invert, express.

Step 3.2. Require a candidate to pass all four checks. For Gate 3 (IT CUTS), identify three specific claims it would exclude. Preserve contradicting evidence in the record and explain its effect on the interpretation.

Step 3.3: Generate at least three structurally distinct rival arcs before committing (tragedy / structure-decided / contingency / convergence). Rank by fewest inconsistencies with the corpus, not most consistencies. Name the runner-up and the evidence that would have favoured it in the delivered notes.

See [resources/designing-principle.md](resources/designing-principle.md) for the four gates, worked candidates across five domains, and the rival-arc matrix.

**Step 4: Triage all 22 steps**

Step 4.1. Return a table covering all 22 steps. Mark each PRESENT with a source, ABSENT with the missing evidence, or NOT APPLICABLE with the reason the step does not apply.

Step 4.2. Check all seven mandatory steps. If a mandatory step lacks support, stop and request a new form assessment. An adjacent event or an inference cannot establish a mandatory step.

Step 4.3. Complete a warrant card for each PRESENT step. Name two other events a writer pursuing a different ending might select. If a search yields fewer than two, record the gap and leave the comparison incomplete. Never invent alternatives.

Step 4.4: Declare the START TYPE (community / running / slow). If slow, report the structural risk before proceeding.

See [resources/twenty-two-steps.md](resources/twenty-two-steps.md) for all 22 with functions, system variants, and triage defaults.

**Step 5: Resolve empty slots and choose the shape**

Step 5.1: For each ABSENT slot, pick a move from [The Empty-Slot Decision Table](#the-empty-slot-decision-table). Log the slot and the move chosen.

Step 5.2: Enforce the budget: at most ONE inference-filled slot in the whole piece, never at the climax or the thesis sentence. If two or more major slots are empty, Move 3 (change the architecture) is mandatory.

Step 5.3: Choose one dominant movement shape and at most one secondary. If not linear, every strand must carry all seven mandatory steps or be cut.

**Step 6: Moral spine, revelations, scene weave, stop**

Step 6.1: Build the moral-argument spine only where supported, mapping each element to evidence and leaving unsupported elements visibly EMPTY or NOT APPLICABLE. "No moral argument available" does not by itself change the frozen STORY form. If the non-moral mandatory story warrants still hold, retain that form without a moral thesis. If the evidence instead supports only an explanatory account, stop and return a re-triage request; do not continue this skill in an undeclared explanatory mode.

Step 6.2. Record each revelation separately. Identify who learns what and when. Rate intensity from 1 to 10 by the size of the resulting change in goal, motive or plan. Check whether the changes grow and the intervals shorten, recording exceptions. These tests apply to this Truby sequence. A temporary gain or loss in the reader’s hope can occur at any point. Keep reader discoveries distinct from a participant’s decisions. Classify information that changes neither as exposition.

Step 6.3: Emit the scene weave: ONE line per scene, max 200 characters, tagged with step, strand, and reveal, plus the construction fields (whose desire / opposition / plan / endpoint / twist). Re-check every reorder against source dates. Then stop. Do not write prose.

Validate using [resources/evaluators/rubric_narrative_arc_mapping.json](resources/evaluators/rubric_narrative_arc_mapping.json). **Minimum standard**: average score >= 3.5.

## Step-Fit Triage

**The mandatory seven.** In this application of Truby’s model, all seven steps require evidence. A story might follow a different structure if a step is missing.

| Mandatory step | Person variant | System variant |
|---|---|---|
| Weakness and need | The flaw ruining their situation | Structural fragility, dependency, or unexamined assumption |
| Desire | The visible goal pursued | The goal participants collectively and verifiably pursued |
| Opponent | Who wants the same thing | Competing faction or force pursuing the same goal by incompatible means |
| Plan | How they intend to get it | The dominant strategy, standard, or consensus approach |
| Battle | The decisive confrontation | The decisive contest: one vote, one quarter, one decision |
| Self-revelation | What they learn | What participants learn, evidenced by a change in behavior |
| New equilibrium | The changed steady state | The changed steady state, explicitly higher or lower than the start |

**Optional steps.** Report ABSENT where the record lacks evidence for a ghost, fake-ally opponent, attack by an ally, gate or gauntlet, opponent’s self-revelation or audience revelation.

**Pacing.** Compare the number of steps before and after the plan. If most of the outline concerns the setup, look for evidence of attempts, counteractions and discoveries during the struggle.

## The Empty-Slot Decision Table

| Move | When | What it looks like |
|---|---|---|
| **1. DECLARE THE ABSENCE IN THE BODY** (default) | Any optional empty slot | “No source records what was decided in that room.” |
| **2. DOWNGRADE AND SUBSTITUTE** | An adjacent event exists but was not treated as pivotal at the time | "The nearest thing to a turning point in the record is the March supplier audit, though nobody then treated it as one." |
| **3. CHANGE THE ARCHITECTURE** | Two or more major slots empty | Re-run rival arcs with shapes that do not need the missing slots: chronicle, braided comparison, taxonomy, single-question investigation. |

**Limits on inference**

- Label an inference within two sentences in the main text, in the same style as the surrounding prose. Mark the qualification as required. An endnote alone is insufficient.
- Use at most one inference-filled slot per piece. Keep it out of the climax, revelations and thesis. This is a local limit.
- Never invent an event or motive. A supplier changing terms cannot establish a betrayal by itself.

## Story-Movement Shapes

| Shape | Select when | Typical fit |
|---|---|---|
| Linear | One subject, one intense desire, causal explanation | Biography, single-incident post-mortem, one-firm case |
| Meandering | A broad inquiry with modest stakes and little conflict | Landscape surveys, field reviews |
| Spiral | The same event or claim re-examined at deeper levels each pass | Forensic accounting, replication analyses, root-cause retrospectives |
| Branching | Paths splitting from central points, each a complete sub-world | Supply-chain tiers, protocol ecosystems, taxonomy explainers |
| Explosive | Simultaneity itself is the argument, rendered by deliberate crosscutting | Systemic crises only |

Prefer linear or spiral structures unless another arrangement serves the designing principle better. Record the reason for the choice. Use the explosive shape only when the argument depends on simultaneous events. Name each strand, verify all seven steps in each, and specify where they alternate.

## Guardrails

- Keep the full assessment table, including reasons for all absent or inapplicable steps. Never invent a gap to meet a quota.
- Verify opponents with `narrative-opposition-web`. A losing party’s motives cannot be deduced from the outcome. Check that additional parties have documented effects after the plan begins.
- For each major outcome, consider the strongest evidence for individual skill and intent. Explain why you accepted or rejected that reading. Replace claims of system intent with a named actor or an observed mechanism, such as a vote or a price change.
- Log every departure from chronology. Check source dates and record when each person could have known the relevant fact.
- Support structural decisions with evidence from this case. Examples from films illustrate a technique but cannot establish a real person’s motive or a decisive confrontation.
- When repeated actions can trade places without changing the argument, combine them into one beat. Distinguish setbacks from the single apparent defeat.
- Preserve necessary qualifications. If the plan needs more than roughly one disclosure, hedge or alternative explanation per 250 words, reassess the structure. This is a local review threshold.
- Never force a moral conclusion. A change to EXPLANATORY requires a logged return to triage and a new frozen contract. Stop at the request for that review.

## Quick Reference

**Key resources:**
- **[resources/twenty-two-steps.md](resources/twenty-two-steps.md)**: all 22 steps with function, system variant, triage default, and the evidence each requires; start types; multistrand rule; scene-weave output spec
- **[resources/designing-principle.md](resources/designing-principle.md)**: the four discrimination gates, worked good/bad candidates across five domains, the rival-arc matrix, genre disclosure and suppression-set reinstatement
- **[resources/slot-warrants.md](resources/slot-warrants.md)**: the structural slot warrant card, hindsight-determinism procedure, moral-argument spine, revelation audit, agency audit, system translation table, GOOD/BAD output gate
- **[resources/evaluators/rubric_narrative_arc_mapping.json](resources/evaluators/rubric_narrative_arc_mapping.json)**: quality scoring

**Inputs required:**
- **Precondition (hard):** a frozen spine contract from `narrative-form-triage` declaring the form STORY NARRATIVE. Any other declaration — EXPLANATORY NARRATIVE, MULTI-NODE GATHERING, DO NOT NARRATE — means this skill does not run. No contract means run the triage first, not this.
- A research corpus with dated, attributable sources
- The known outcome or finding (the endpoint already exists in researched material)
- Target length for this formal method’s step and revelation targets. Keep those counts separate from scenes. One scene can carry several steps, and a summary can convey a turn. Use `story-arc-review` separately for conversational advice on length.

**Outputs produced:**
- Subject-level declaration and source ledger (primary/secondary, interest tag, selection rule)
- Endpoint-first derivation with contemporaneity gate results
- One designing principle plus the three claims it excludes, and the named runner-up arc
- The 22-step triage table: PRESENT (source) / ABSENT (reason) / NOT APPLICABLE
- Warrant card per PRESENT slot; empty-slot log with the move chosen for each
- Moral-argument spine with unsupported elements marked EMPTY or NOT APPLICABLE. If the form needs to change, return the re-triage request and stop.
- Revelation sequence with intensity ratings justified by course change
- Tagged scene weave, one line per scene, and nothing beyond it
