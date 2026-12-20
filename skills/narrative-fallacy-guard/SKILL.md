---
name: narrative-fallacy-guard
description: Reviews a nonfiction plan or draft for hindsight bias, unsupported causation, survivorship bias and omissions. Use when assessing a past decision, explaining an outcome, or checking whether the emphasis in a history, biography, study or post-mortem matches the evidence.
---

# Narrative Fallacy Guard

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [What Each Failed Check Produces](#what-each-failed-check-produces)
- [Banned Constructions and Their Licences](#banned-constructions-and-their-licences)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Help the writer see what a participant could have known when the decision was made and what became clear only afterward. Compare the proposed account with the dated evidence, including the cases it leaves out.

Use `writing-structure-planner` to plan the structure, `narrative-opposition-web` to check proposed antagonists and `narrative-evidence-ledger` for causal grades and the omission set. Use `causal-inference-root-cause` for causal analysis, `narrative-fidelity-audit` for a draft's factual and contextual checks and `cognitive-fallacies-guard` for visual claims.

## Core Principles

1. Each check produces a label, disclosure or revision. Keep the original claim in the audit record.
2. Recheck interpretations made with knowledge of the outcome. A turning point apparent today may have looked routine at the time.
3. Check selection and emphasis across the whole piece. Even a series of well-sourced sentences can leave out important counterexamples.
4. Keep disclosures within two sentences of the claim and equally prominent in the body.
5. For each major outcome, assess the strongest explanation based on people's actions. Give your reason for accepting or rejecting it.
6. Record the source's date, interest and relationship to the event. A source written at the time can still favor one side.
7. When the explanation requires more caveats than the budget allows, choose a structure better suited to the evidence.

## Workflow

Copy this checklist and track your progress:

```
Narrative Fallacy Guard Progress:
- [ ] Step 1: Build the source ledger (date + interest + primary/secondary)
- [ ] Step 2: Audit the structural slots against the outcome date
- [ ] Step 3: Run the per-sentence passes (outcome-blind rewrite, inevitability audit, overshoot check)
- [ ] Step 4: Check comparison cases, counterfactuals, emphasis and omissions
- [ ] Step 5: Assess who influenced the outcome, place disclosures and deliver the log
```

**Step 1: Build the source ledger**

Step 1.1: Record these three fields for each source.
- DATE: the published date, plus the date of the events it describes.
- INTEREST: who paid, who benefits, what the author was selling or defending.
- CLASS: primary or secondary, contemporaneous or retrospective.

Step 1.2: Apply the causal grades in `narrative-evidence-ledger`. A later book attributing a decision to a memo establishes the author's interpretation. To assign L1 MECHANISM, obtain evidence that the memo influenced the decision. When a retrospective secondary source is the only support, use L3 SEQUENCE or L5 CONJECTURE.

Step 1.3: Specify what determined inclusion. For example, the records might cover only firms that survived, published papers, systems that retain logs or people who agreed to interviews. Use this selection rule in Step 4.

See [resources/audit-procedures.md](resources/audit-procedures.md) for the ledger fields and the primary-vs-secondary downgrade table.

**Step 2: Audit the structural slots**

Step 2.1: List every structural slot the piece uses (inciting incident, each turning point, revelation, climax, resolution) and the event you have placed in each.

Step 2.2: For each slot record four dates: the event date, the date of the earliest source found in the supplied/searched corpus that treats the event as significant, the outcome date, and the date of the source you actually cited. If the earliest-significance date falls after the outcome date, tag the slot RETROSPECTIVE-ONLY.

Step 2.3: For every RETROSPECTIVE-ONLY slot, run the substitution test: name two other events in the same window that a narrator with a different ending would have chosen instead. Record the search scope and the alternatives found, up to two. If fewer are supported, state that limit; do not invent events or treat a documented search as unperformed.

Step 2.4: For a RETROSPECTIVE-ONLY event, qualify the causal language or disclose in the body that the significance emerged later. Hindsight alone cannot disqualify a documented cause. Slow demographic shifts and changes in measurement can become apparent long after they start.

Step 2.5: Check how each proposed disruption was measured. A new definition, change in coverage, reclassification, merger or logging change can create an apparent shift in the data.

**Step 3: Run the per-sentence passes**

Step 3.1: OUTCOME-BLIND REWRITE. Identify words that judge a person's decisions, such as “visionary”, “reckless”, “disciplined” or “complacent”. For each judgment, cite and date a source that predates the outcome in the text. Otherwise describe the action, available information and alternatives. Apply the same test to judgments about systems, such as “an efficient market” or “an inevitable standardisation”.

- **Flip test.** Would you judge the decision the same way if the result had gone the other way? Use this test only for decisions.
- **Separation test.** Describe the decision and its result in separate sentences. Judge the decision using the information available at the time.

Step 3.2: INEVITABILITY AUDIT. Extract every causal sentence. For each, seek contemporaneous expectations and a documented live alternative; record missing evidence rather than reconstructing beliefs. An absent alternative in the archive does not prove inevitability. Enforce the evidence limits below. Include a forecast-vs-outcome beat only if an actual documented prediction and outcome support it; otherwise report searched/not found, unavailable, or not applicable. Never invent a wrong forecast to satisfy the form.

Step 3.3: OVERSHOOT CHECK. Compare the draft with the ledger: did editing weaken a warranted L1 mechanism claim without reason? If so, restore only the strength and scope its evidence supports and assess documented alternatives. If the ledger contains no supported L1 claim, zero confident causal assertions is correct. Report that limit; never promote correlation, sequence or conjecture merely to meet a claim-count target.

Step 3.4: ANACHRONISM FLAG. If the account applies a category, metric or moral framework that came later, say so in the body. Leave the broader judgment about using present-day categories to the writer.

See [resources/audit-procedures.md](resources/audit-procedures.md) for worked bad-and-good rewrites of each pass across five domains.

**Step 4: Check the whole account**

These checks are required even if every sentence passes Step 3. See [Guardrails](#guardrails).

Step 4.1: GRAVEYARD PASS. For every claim that an action explains a success, seek at least two cases where the same action had a different result. Report the outcome in the body.

- Counterexamples found. Narrow the claim.
- Search completed with no counterexamples found. State what you searched and the result.
- Only one case exists or the comparison population cannot be observed. State that the base rate for this action is unknown. Never invent a comparison.

Step 4.2: COUNTERFACTUAL GATE. Test any proposed alternative history for clarity, compatibility with the surrounding conditions (cotenability), minimal changes, historical consistency, theoretical consistency and statistical consistency. Identify it as hypothetical in a separate block, sidebar or clearly marked paragraph. Never present an imagined alternative as a documented scene.

Step 4.3: PROPORTION AUDIT. Record causal weight before choosing the arc. Compare each event's word count with the strength of its evidence and its causal weight. Flag cases in the top fifth for words and bottom fifth for evidence. Also flag cases in the top fifth for causal weight and bottom fifth for words. Require a written reason for each discrepancy before rebalancing.

Step 4.4: OMISSION CHECK. List every corpus item appearing nowhere in the draft and state why for each. Any item that would weaken the spine and was omitted without a stated reason is a cherry-pick and must be reinstated.

See [resources/audit-procedures.md](resources/audit-procedures.md) for the six-test counterfactual gate with admitted and rejected examples, and the proportion table format.

**Step 5: Explain the role of decisions and deliver the audit**

Step 5.1: For each major outcome, record an AGENCY READING. State the strongest case that skill, intent or a particular decision affected the result. Identify the evidence that led you to accept or reject that account.

Step 5.2: Keep each disclosure within two sentences of the claim it qualifies in the body. Give it the same prominence as the claim. Mark it NON-REMOVABLE and check again after revisions.

Step 5.3: Count hedges, contingency notes and disclosures per thousand words using [resources/disclosure-and-budget.md](resources/disclosure-and-budget.md). If the count exceeds the budget, choose a structure that needs fewer unsupported elements. Consider a chronicle, braided comparison, taxonomy or single-question investigation.

Step 5.4: Include the audit log with the deliverable. Record the four dates for each structural choice, judgments that failed the flip test, comparison results, omissions and reasons, agency readings and the hedge count.

Validate using [resources/evaluators/rubric_narrative_fallacy_guard.json](resources/evaluators/rubric_narrative_fallacy_guard.json). **Minimum standard**: average score >= 3.5, and no score below 3 on "Expensive Checks Actually Run".

## What Each Failed Check Produces

Record the identified issue and the action taken. Retain the claim in the record.

| Check | Failure looks like | Required output on failure |
|---|---|---|
| Retrospective slot audit | Earliest significance date is after the outcome date | Body sentence: "the supplied corpus contains no contemporaneous source treating this as a turning point", plus a downgraded verb |
| Substitution test | Alternatives asserted without a recorded search or sources | Run and record the search; report supported alternatives or the evidence limit |
| Outcome-blind rewrite | Adjective has no dated pre-outcome source | Replace with action + information set + alternatives, written as vivid specifics |
| Flip test | Sentence would not have been written that way under the opposite outcome | Rewrite so the evidence, not the ending, supplies the judgment |
| Separation test | One sentence carries both decision quality and outcome quality | Split into two sentences; the outcome sentence may not supply the decision adjective |
| Inevitability audit | Banned construction with no live alternative named | Replace with contingency language, or state the binding constraint that made it overdetermined |
| Overshoot check | A supported L1 claim was weakened below its warranted strength | Restore only its supported scope/strength; zero L1 claims in the ledger permits zero confident causal claims |
| Graveyard pass | No comparison entities found | State the search and the finding, or state "base rate unknown" in the body |
| Counterfactual gate | Fails any of the six tests | Reject the node, or narrow the antecedent until it passes |
| Proportion audit | Words and evidence tier are inverted | Written justification, or rebalance; never a mechanical word quota |
| Omission check | Corpus item absent with no stated reason | Reinstate it |
| Source ledger | L1 MECHANISM sourced from a secondary retrospective | Downgrade the tag to L3 or L5 |
| Hedge budget | Over budget per thousand words | Change the architecture; do not add caveats |
| Agency reading | Missing or dismissed without evidence | State the interpretation and evidence and explain the decision |

## Banned Constructions and Their Licences

Treat these as audit triggers in Step 3.2; they must not add certainty beyond the ledger:

- "inevitably", "was always going to", "was bound to"
- "the writing was on the wall", "in retrospect it is obvious"
- "set the stage for", "paved the way", "the seeds of its own destruction"
- "primitive", "advanced", "matured into"

A named live alternative demonstrates contingency; it does not license "inevitably" or "was bound to". Necessity requires a documented binding constraint and explicit conditions that rule out the relevant alternatives. Missing records are not that proof. Attribute a participant's prediction as their belief rather than adopting it as fact. Causal wording still requires the ledger's L1 warrant; disclosure alone never upgrades a tier.

Choose wording that fits the source, such as “persisted given”, “survived the conditions of” or “received funding”. Claims about what people expected require evidence from those people.

Three hypothetical examples show how to describe the alternatives that were available at the time.

- **Outage review.** “The undersized connection pool inevitably led to the cascade” overlooks when the team could have made a change. Describe the 2021 traffic assumptions, two requests to increase capacity and the migration deadline that took priority. Logs show the pool filled within ninety seconds of the retries.
- **Protocol history.** “The format matured into the industry standard” obscures the alternatives. Three formats worked in 1997. Two lost their sponsors within four years. The remaining format shipped with a widely used operating system. That evidence supports a distribution advantage. It leaves design quality open.
- **Lab history.** “The 2014 result foreshadowed the retraction” gives the reader hindsight. The notebook attributed the failed replication to instrument drift, a familiar issue at the time. The first record interpreting the result as a warning dates to 2019.

## Guardrails

**Requirements:**

1. Retain the original evidence. A failed predictability test can limit what the account explains. A comparison involving a single case can leave the base rate unknown.
2. Complete Step 4. If circumstances prevent it, identify the incomplete checks prominently in the deliverable and state the limits of the review.
3. Preserve each disclosure in the body within two sentences of the relevant claim, at the same level of prominence.
4. State whose interests each source served and whether you sampled other views. A contemporaneous account may come from the only promoter willing to speak.
5. Include an agency reading for each major outcome. Its absence fails the rubric.
6. Restore any documented mechanism omitted to simplify the arc, even if this requires changing the structure.

**Review questions**

- After removing a judgment, did you give specific evidence such as two quarters of cash and one letter of intent?
- Does the account give both circumstances and individual choices their supported weight?
- Could a reader find the strongest evidence against the interpretation?
- Are hypothetical alternatives clearly marked and separate from recorded events?
- Did revision preserve the disclosures and their placement?

**Attribution caveats to carry into any output:**
- The process-tracing test names (straw-in-the-wind, hoop, smoking-gun, doubly decisive) come from Van Evera and Bennett, as presented by Collier.
- The six-part counterfactual gate is Tetlock and Belkin's. The seven-band likelihood ladder with its numeric ranges is ICD 203's published lexicon.
- "Graveyard pass", "overshoot check", and "substitution test" are this skill's own labels. They name procedures assembled from several literatures. Do not cite them as canonical terms.
- Every numeric threshold in [resources/disclosure-and-budget.md](resources/disclosure-and-budget.md) is a derived default for this skill, not a published figure.

## Quick Reference

**Key resources:**
- **[resources/audit-procedures.md](resources/audit-procedures.md)**: the six audits in full, with slot tables, the flip and separation tests, the counterfactual gate, the proportion table, and bad-and-good rewrites across post-mortems, biography, supply chain, protocol history, and research writeups
- **[resources/disclosure-and-budget.md](resources/disclosure-and-budget.md)**: disclosure placement rules, hedge budget arithmetic, the likelihood and confidence lexicon, source ledger fields, the agency-reading template, and the ship log format
- **[resources/evaluators/rubric_narrative_fallacy_guard.json](resources/evaluators/rubric_narrative_fallacy_guard.json)**: quality scoring

**Inputs required:**
- The draft or the planned structure, with its structural slots identified
- The corpus, with source dates and provenance available
- The outcome date (the date after which everything in the piece is written with hindsight)

**Outputs produced:**
- Slot table with four dates per slot and its retrospectivity tag
- Rewritten evaluative sentences with the flip and separation tests applied
- Inevitability audit results, the supported forecast-vs-outcome beat or its unavailable/not-applicable status, and the evidence-based overshoot verdict
- Graveyard result, counterfactual nodes admitted and rejected, proportion table, omission list with reasons
- The agency reading for each major outcome
- Hedge budget count and, if binding, an architecture recommendation
- The audit log with the deliverable
