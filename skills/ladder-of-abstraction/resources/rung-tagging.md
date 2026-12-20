# Tagging and repairing a passage

Use these examples for steps 2–4. The cases here are exercises with illustrative records. For a published example with source links, see [the flood analysis](space-and-time.md).

## Decide what the paragraph asks readers to understand

| Rung | Person | System |
|---|---|---|
| R1 | An individual's action in a documented moment | A dated transaction, incident or measurement with a source and units |
| R2 | The person's responsibilities or routine | The rule, policy or mechanism behind an observed event |
| R3 | A pattern across people or periods, with boundaries and exceptions | A comparison across incidents, sites or operating conditions |
| R4 | The consequences for identifiable people | The significance of the documented pattern, including who bore the costs |

Choose one dominant tag per paragraph. In a mixed paragraph, record why you chose it and check every broader claim separately. To measure the share of R2 sentences, classify sentences independently of their paragraphs.

- A count with no population or period can leave a generalization at R2. Ask for the denominator, period, unit and comparison before treating a percentage as evidence.
- A description of a typical worker arriving at six is R2. An identified employee clocking in at 05:48 on January 14 in a particular register can be R1.
- A sensory description of a routine needs an identifiable occasion and observer. Without them, remove the sensory claim and retain whatever summary the sources support.
- A composite cannot serve as an instance. Preserve the distinction between a measured aggregate and an individual record.
- An R3 claim must be specific enough to identify a case that would contradict it. A proposed R4 interpretation needs the [counter-sentence test](top-rung-discipline.md#the-counter-sentence-test).

## When the subject is a system

Look for the first recorded indication of a change, such as a failed settlement or a reading outside tolerance. Prefer a timestamp, units, normal range, named observer and documented response. State only what the record contains. Next explain what the reading measures before comparing across cases.

For each R2 sentence, identify the subject and verb. Mechanical descriptions such as “timed out” usually suffice. When language implies a choice, emotion or inevitable development, try these repairs in order.

1. **Name the actor.** Identify which holders sold and when rather than attributing punishment to the market.
2. **Name the mechanism.** State the fee schedule and confirmation interval that affected payment.
3. **Describe selection.** If the records support it, identify which carriers lost margin and left a route and which remained.
4. **Attribute intent.** Identify the person and the relevant meeting, memo or statement.

If none is supported, log a gap. Check that the number of passives obscuring an actor has not increased. Permit at most one explicitly flagged figurative reference per major section, only if its mechanism can be named and the wording cannot be mistaken for an assertion of intent. Apply any stricter limit in the calling workflow.

## Three worked repairs

These excerpts illustrate individual decisions. Apply the full run rules to the whole passage before clearing it.

### A. Logistics

**Before.** Three paragraphs on constraints, utilization and congestion followed by a broad statement about the fragility of connected systems.

**Tags.** R2, R2, R2, R4. Rules 1, 2, 3, 5 and 6 apply. The interpretation could fit almost any transport story. Rule 4 concerns a direct R1-to-R4 jump, which does not occur here.

**Repair.** Start with the first missed departure in the terminal log. Explain the reservation policy. Compare all recorded missed departures with later available slots, including departures rebooked the same day. If delays persisted after this blockage, specify which routes, how often and for how long. Close on the rescheduled departure of the first shipment.

### B. Model evaluation

**Before.** Two sentences describing performance degradation and distribution shift followed by a claim about the limits of scale. Tags R2, R2, R4. Two of three sentences are R2.

**Repair.** Locate the score at one checkpoint. Define which test items count as rare. Compare that group's change with common items across checkpoints, including any exceptions. A difference in accuracy supports a comparison within this test set. An explanation involving the training process needs separate evidence. Revisit the item whose answer changed.

### C. Biography

**Before.** Two paragraphs on delegated authority and a general claim about trust. Tags R2, R2, R4.

**Repair.** Start with a signed refusal. Identify the approval rule, then compare which requests this person approved or delegated across the period. Check whether anyone else could have acted and what other constraints applied. Two signatures can document decisions. Alone they cannot show an inability to trust others or establish the cause of a delay. Revisit the date on the original request.

## Repair choices

| Finding | Check before proposing a change |
|---|---|
| STALLED RUN | Can two explanations be combined without losing a distinction? |
| UNGROUNDED ASCENT | Is the relevant particular already available elsewhere in the material? |
| MIDDLE-RUNG TRAP | Can a nearby sourced example illustrate how the mechanism works? |
| ALTITUDE JUMP | What explanation or comparison connects the incident to its implications? |
| FLOATING OPENER | Which documented event first made the claim worth investigating? |
| MISSING A-FRAME | Which earlier detail has a new significance by the end? |

**Excessive alternation.** A pallet arrival, a definition of a transfer depot, a departure, an explanation of transfer times, a delivery and a description of the network alternate R1 and R2. Group the movements in order. Keep only explanations needed to understand that route. Recheck the closing detail and the run lengths after regrouping.

## Gap log

| Field | Example |
|---|---|
| Reference | GAP-04, paragraph 12 |
| Missing instance | A documented case of skipped requalification |
| Artifact needed | A supplier change order or approval record |
| Where searched | Supplier correspondence and recall exhibits, 2019–2021 |
| Interim treatment | Keep the supported description of the process. Omit the unconfirmed exception. |
| Escalation | Report the gap now. At three in a section, pause that section and identify the additional reporting needed. |
