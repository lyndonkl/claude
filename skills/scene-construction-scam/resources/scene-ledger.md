# The Scene Provenance Ledger

Complete one row per candidate before drafting. If a required field is missing, record the gap and withhold the scene. Track the proposed disposition first and update it after the checks.

## Schema

| Field | Required | Content | Common defect |
|-------|----------|---------|---------------|
| `scene_id` | yes | Stable handle the draft cites | — |
| `date_place` | yes | Exact as the source carries it | Implying finer precision than the source. A source that says "March 1978" does not license "early March" |
| `actors` | yes | Named real people, or named systems | Composites; the unnamed engineer/trader/customer who exists to voice the thesis |
| `setting_specifics` | yes | Two or more recorded physical or observable conditions of the place | Weather, light, and mood written because that is what scenes look like |
| `system_state` | if protagonist is a system | Observable state at that moment: price, queue depth, latency, inventory, yield, error rate | A want, a belief, or a decision in this field |
| `action_sequence` | yes | Three or more ordered observable events, each with its own pointer | A state of affairs recorded as an action |
| `pointers` | yes | External artifacts only: page, section, timestamp, line number, table cell, commit hash, URL with retrieval date | "The 10-K" is not a pointer. "10-K FY2023 p.47, risk factors" is |
| `interior_states` | yes if any appear | Per claim, a class: A / B / C / D (see below) | Class D present |
| `drift_proportion` | yes | Typical of the period, or atypical? Plus the flag text that will appear on the page | Scene chosen because it was vivid, unflagged |
| `subtraction_log` | yes | What was cut from this moment; whether the remainder implies a different frequency or magnitude than the record | Cuts reviewed one at a time instead of as a set |
| `contested` | yes | Any conflicting source values, both retained | Silent resolution to the better-sounding value |
| `disposition` | yes | built / demoted / research request / declared absence / cut | "Drafted and flagged", which is not a disposition |

## Interior-state classes

Applies to any claim about a thought, feeling, intention, belief, expectation, or motive.

| Class | Basis | License in prose |
|-------|-------|------------------|
| **A** | The person stated this about that moment | Attribute the account and preserve its timing and certainty. Record the source in notes |
| **B** | Contemporaneous document: email, memo, log, diary, filing, transcript | Identify what the person actually expressed. Cite the document nearby. A log of behavior alone belongs in C |
| **C** | Behavioral inference from an observed or recorded action | Render the action only, or mark the inference in the prose: "which suggests" |
| **D** | No basis | **Refuse.** Delete, or convert to the action |

Block any scene with a class D claim. For A and B, preserve the source's own uncertainty and attribution without adding doubt. For C, limit the prose to the action or explicitly qualify the interpretation. Keep the time of recollection distinct from the time of the event.

An institutional expectation requires a filing, minutes, transcript or quoted executive. Never use a system as a conscious observer.

## Composites and aggregates

Never present several people, firms, incidents, shifts or datasets as one case. Where privacy requires anonymity, keep a distinct source identity in the private ledger and disclose pseudonyms.

Label any aggregate on first use, explain its construction and keep it marked throughout the ledger. Attribute only properties true of the aggregate as computed. A median firm cannot inherit the largest firm's revenue and the smallest firm's headcount. Keep aggregates in analysis. Never give an aggregate an individual name, scene, date, place, sensory detail, dialogue, intention or thought. Reserve the term “composite” for the prohibited combination of real cases.

## Blocking checklist

Complete this checklist last. Withhold the scene if any item is unchecked.

- [ ] Every required ledger field is filled for this scene.
- [ ] Every pointer resolves to an external artifact. No pointer resolves into this pipeline's own notes, summaries, or earlier drafts.
- [ ] No SCAM slot was filled by inference.
- [ ] Gate 4 passed: this passage could not have been written without the source material.
- [ ] Interior-state D-count is zero. Class A and B material is unhedged; class C is marked in the prose.
- [ ] No dialogue in quotation marks that is not verbatim from a recording, transcript, or contemporaneous written record. Remembered speech is paraphrased and marked as remembered.
- [ ] No invented sensory material: weather, light, sound, clothing, gesture, room contents, physical sensation.
- [ ] No number the sources do not contain, including a qualitative quantifier converted to a numeral ("several" to "six") and any figure exceeding the source's precision.
- [ ] No composite person, firm, incident, or scene presented as singular. No aggregate carrying a name, a scene, dialogue, intent, a date, or sensory detail.
- [ ] No duration compressed or expanded; no separate events merged into one moment.
- [ ] No actor shown acting on information that post-dates their action.
- [ ] Documented source conflicts are both in the text, not silently resolved.
- [ ] The drift-and-proportion flag is on the page for any atypical scene.
- [ ] The subtraction log was reviewed as a set, and the remainder does not imply a different frequency, magnitude, or balance than the full record.
- [ ] No system holds a want, a belief, or a decision. Personification appears at most once, explicitly.
- [ ] Transition and summary sentences carry pointers too. No unsourced abstract-state assertion ("by then the pressure was impossible to ignore").
- [ ] The word "verified" appears nowhere. Facts were sourced, not checked.
- [ ] Every asserted detail has evidence. Emotional plausibility cannot justify a missing observation.

## Generating the note on sources

Use the completed ledger and deviation log. Name the sources, their limits, any missing records and the treatment of atypical cases or disagreements. State important limits in the text as well. Every clause in the note must be traceable. A general disclaimer cannot authorize invented detail.

For a hypothetical port report, a note could identify the berth logs used, give the dates of missing discharge records and state that no participant was interviewed. Include each point only when the ledger supports it.
