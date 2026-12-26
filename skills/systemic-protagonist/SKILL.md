---
name: systemic-protagonist
description: Helps writers explain how a system behaves and who makes decisions within it. Use for accounts of markets, institutions, protocols, codebases, supply chains or ecosystems, especially when observed outcomes differ from a stated purpose or a draft gives the system human intentions.
---

# Systemic Protagonist

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [The POSIWID Character Sheet](#the-posiwid-character-sheet)
- [The Agency Ledger](#the-agency-ledger)
- [Climax Types for a Subject With No Battle](#climax-types-for-a-subject-with-no-battle)
- [Domain Failure Profiles](#domain-failure-profiles)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Use this method when the reader needs to understand a system through specific events. Identify what a participant could observe, what the system repeatedly did and where the two accounts differ.

Start with the claims in `narrative-evidence-ledger` and the form decision in `narrative-form-triage`. Use `narrative-fallacy-guard` to check hindsight and survivorship bias and `mcphee-structure-derivation` to arrange explanatory material. Leave analysis of opposition to `narrative-opposition-web`. In that method, corner B represents a constraint. Attribute any values to a person whose views are documented.

## Core Principles

1. Explain how constraints and feedback affect what the system does under different conditions.
2. Compare its stated purpose with the outcomes its rules consistently favor. Look at what a market pays for, whom an institution promotes or what a codebase makes easy.
3. If the stated purpose fits the observed results, report that agreement. An explanation can be useful without a dramatic conflict.
4. Identify the actor or mechanism behind a change. “The market wanted higher yields” implies knowledge of intent. “Prices were observed to decline” leaves the cause unclear.
5. Explain who had both the authority and the information to act differently. A description of the system should preserve individual responsibility.
6. Follow a person when their experience reveals how a constraint works. If their own choices and development become the primary subject, reconsider the form with the writer.

## Workflow

Copy this checklist and track your progress:

```
Systemic Protagonist Progress:
- [ ] Step 1: Confirm the subject, evidence and likely errors for this domain
- [ ] Step 2: Build the POSIWID character sheet (two regimes, mandatory residual)
- [ ] Step 3: Select the participants and the unit to follow
- [ ] Step 4: Locate the first sign of change and test whether it altered later outcomes
- [ ] Step 5: Summarize the finding and check agency and responsibility
- [ ] Step 6: Drift check and handoff
```

**Step 1: Check the scope and sources**

Step 1.1: State in one line whether the subject is the system or a participant in it. Stop this method if the writer wants to follow the participant as protagonist.

Step 1.2: Count the dated records that establish settings, observations and responses. These may include readings, transcripts, memos, logs and filings. If all the evidence is secondary and abstract, supply only the character sheet and the five-sentence summary (billboard). Mark the scenes `INSUFFICIENT GROUND-LEVEL MATERIAL` and recommend explanatory prose. Never invent sensory details.

Step 1.3: Select the relevant [domain profile](#domain-failure-profiles) and identify the most likely error.

**Step 2: Build the POSIWID character sheet**

Step 2.1: Answer all eight questions in [The POSIWID Character Sheet](#the-posiwid-character-sheet), citing evidence per line.

Step 2.2: Apply the TWO-REGIME TEST. Compare behavior in at least two operating conditions, such as boom and bust, normal operation and an outage, or periods with and without funding. If only one condition is documented, mark the character sentence `UNSUPPORTED` and look for further records or a wider time window.

Step 2.3: Record at least one residual, an outcome the proposed pattern fails to explain. Include it in the final piece. If none is documented, mark the field incomplete and review the evidence. Leave room for chance, error and earlier decisions that constrained later ones.

Step 2.4: Describe any gap in one sentence. If there is none, return `NO DRAMATIC ENGINE` with the reason and recommend another subject or a longer time window.

See [resources/posiwid-character-sheet.md](resources/posiwid-character-sheet.md) for the field-by-field procedure, three filled examples, and the reform-attempt ledger.

**Step 3: Choose people and a unit to follow**

Step 3.1: Apply the gateway-proxy admission test in [the reference](resources/entry-points-and-peaks.md) to each proposed participant. A gateway is a person whose experience illustrates one line of the character sheet. Document their initial misunderstanding and what changed their view. Include a paragraph on what they got wrong or could not see.

Step 3.2: For the DELETION TEST, ask whether the system claim still has evidence if you set the participant's story aside. For the RATIO TEST, compare paragraphs describing the person's thoughts with those explaining the mechanism. If the thoughts dominate, revisit the subject choice.

Step 3.3: Explain in the text how the participants were selected, who declined or could not be reached, and whether those omissions favor any participant.

Step 3.4: If the plan follows a traveling object, choose the smallest concrete unit you can trace from start to finish. Verify the four constraints in the reference. Check the transfer at each stop. For the GIMMICK TEST, ask what the reader would lose without that unit. Remove the device if it explains nothing. A person’s documented actions or a continuous operation may carry the explanation instead.

See [resources/entry-points-and-peaks.md](resources/entry-points-and-peaks.md) for both tests and the station-list procedure.

**Step 4: Show how the change became observable**

Step 4.1: Identify the first documented sign that a measurement crossed a meaningful threshold. Use the precision of the instrument. Limit what an observer could know to records available at that time.

For example, a timestamped order log can establish when a specific queue filled. Earlier and later entries at that site can establish how often it happened that shift. To make a claim about several warehouses over a season, compare those locations and dates. The wider claim covers more places and more time while losing details of the individual order. Return to the order to show what changed for someone handling it.

Step 4.2: State whether the threshold is a property of the SYSTEM or of the MEASUREMENT.

Step 4.3: Test whether the same inputs produced different results afterward. For a story requiring a climax, compare the five types below with the evidence. In an explanatory narrative, a routine observation can show how a process works. Preserve the chosen form and skip a climax the material does not support.

Step 4.4: Record every attempted reform. Include at least one partial success or state the documented conditions under which this system has changed. If evidence of both is missing, flag the gap before handoff.

**Step 5: Billboard, verbs, and responsibility**

Step 5.1: Give the finding in a five-sentence summary (billboard). Identify the system and scope, quote its stated purpose, describe its observed behavior, quantify a consequence of any difference and explain the basis and limits of the account.

Step 5.2: Produce an agency ledger that specifies which verbs the evidence supports. Apply it to any draft under review, then check whether the revisions introduced passive descriptions that omit the actor.

Step 5.3: Check responsibility for every outcome attributed to the system. If someone had both the authority and information to act differently, name them and cite the evidence.

**Step 6: Drift check and handoff**

Step 6.1: Derive the five-sentence summary again from the final evidence. If the finding has changed since Step 5, explain the difference to the writer before revising it.

Step 6.2: Trace each scene, node and quote to a line of the character sheet. Exclude unrelated material or correct the sheet if the evidence warrants it.

Step 6.3: Mark the character sheet as a PLANNING ARTEFACT. Keep internal labels, such as strand names and rung tags, out of the prose.

Validate using [resources/evaluators/rubric_systemic_protagonist.json](resources/evaluators/rubric_systemic_protagonist.json). **Minimum standard**: average score >= 3.5.

## The POSIWID Character Sheet

Answer the eight questions from the record. Cite each line before drafting.

| # | Question | Fail condition |
|---|----------|----------------|
| 1 | Which outcomes recur during this period? | Fewer than five outcomes, or all drawn from one year |
| 2 | Complete **"This system reliably converts ___ into ___."** This is the character sentence. | Evidence covers fewer than two operating conditions |
| 3 | What are the hard constraints — physical, legal, capital, information, latency, headcount — and where is each documented? | Any constraint asserted without a source |
| 4 | What are the feedback loops? Per loop: reinforcing or balancing, the quantity that closes it, the delay. | A loop named without its delay |
| 5 | What does the system fail to measure, and how does that affect its response? | No documented blind spot |
| 6 | What is the STATED purpose, quoted verbatim from a charter, prospectus, mission statement, README, or launch post? | Paraphrased instead of quoted |
| 7 | What is the gap between stated and revealed, in one sentence? | No gap: emit `NO DRAMATIC ENGINE` |
| 8 | Which outcomes does the proposed pattern fail to explain? | At least one documented exception is required in the plan and finished piece |

Stafford Beer formulated POSIWID (“the purpose of a system is what it does”). Donella Meadows describes how observers can infer purpose from behavior in *Thinking in Systems*. Credit the acronym to Beer.

## The Agency Ledger

The rules below also appear in `ladder-of-abstraction` and `narrative-opposition-web`. Keep this table as their source when updating the rules.

Find sentences where the subject is a system, market, technology, institution, disease, algorithm or abstraction. Flag verbs that imply intention (wanted, decided, chose, sought, punished, rewarded, learned, realised, refused) or progress toward a presumed goal (matured, advanced, evolved toward, progressed, naturally moved to). Verbs such as rose, cleared, propagated, saturated, reallocated and queued can describe observable changes.

Four repairs, in preference order:

| Repair | Bad | Good |
|--------|-----|------|
| **Name the actor** | "The market punished the sector." | "Three of the four largest holders sold into the bid across two sessions." |
| **Name the mechanism** | "The protocol wanted lower latency." | "The fee schedule paid 0.4 bps more on blocks confirmed inside 400 ms." |
| **Name the selection pressure** | "The industry evolved toward outsourced fabrication." | "Firms that kept fabrication in-house lost 12 points of margin and exited by 1998; every survivor had outsourced." |
| **Quote the human** | "The project decided to deprecate the plugin loader." | "Okonkwo closed the RFC on 12 March with 'we cannot support two loaders'; neither other committer with merge rights objected." |

If none of the repairs are supported, mark a RESEARCH GAP. Identify what evidence would establish the mechanism.

**Post-pass check.** Count passive descriptions that omit an actor, such as “a decision was reached”, before and after editing. If the count rises, the revision fails. Look for the person or mechanism responsible.

**Personification budget.** Allow at most one deliberately marked personification per major section and explain its mechanism in one line. This is a local editorial limit.

## Climax Types for a Subject With No Battle

Look for a lasting change in how the system responds. These are candidate patterns to test against the record.

| Type | What happens | Example shape |
|------|--------------|---------------|
| **LOOP FLIP** | A balancing loop becomes reinforcing, or vice versa | Retention discounts that stabilised churn begin funding the competitor that causes it |
| **BUFFER EXHAUSTION** | A slack resource reaches zero | Ward beds, chip inventory, dispatch headroom, maintainer hours |
| **CONSTRAINT BINDING** | A previously irrelevant limit determines the outcome | Transformer capacity replaces available land as the main constraint on data centre locations |
| **IRREVERSIBILITY** | An option is lost | A plant closes, a signing key is lost, a file format becomes entrenched or a species goes extinct |
| **LEGIBILITY** | The stated/revealed gap becomes undeniable to insiders, evidenced by a document | An internal memo that names the real objective function in plain language |

**Transfer-function test.** Compare the response to the same inputs before and after the event. If there is no change, keep the event as a scene and use an explanatory form.

**Famous-date check.** Distinguish when the change occurred from when the public learned about it.

**Denouement.** Describe the new stable state and what the system now does with the same inputs. Leave broader questions open. Include proposed remedies only if the records support them.

## Domain Failure Profiles

Identify the most likely error in Step 1 and give the corresponding check extra attention.

| Domain | Dominant local error | Extra check to run |
|--------|---------------------|--------------------|
| Market and financial history | Retrospective inevitability | Compare an actual failed prediction with the result when the record supports it. Otherwise report the search limit. |
| Product / reliability post-mortems | Hindsight plus individual blame | Every blame sentence gets the authority-and-information test |
| ML and research writeups | Assigning intent to models or causal force to correlations | Check verbs such as “wants” and “knows”. Distinguish ablation evidence from correlation. |
| Biography that is really institutional history | Attributing responsibility only to the system | For each such attribution, check who had the authority and information to act |
| Supply chain and logistics | A cherry-picked traversing unit presented as typical | State the unit's representativeness with a distributional fact |
| Epidemiology and public health | Giving a disease human intentions | Check sentences that make a pathogen the grammatical subject |

## Guardrails

**Requirements:**
1. Work in order from character sheet to graded causal claims, node inventory, structure, scenes and prose. Assess causal support before selecting scenes.
2. Require evidence from two distinct operating conditions before describing a pattern as characteristic.
3. Include at least one unexplained outcome in the sheet and finished piece.
4. State who contributed, why and whose views are missing. Explain any likely selection bias.
5. Ensure that the count of passive constructions with omitted actors does not rise.
6. Include a partial success or describe the conditions under which the system has changed.
7. Valid findings include `NO DRAMATIC ENGINE`, `INSUFFICIENT GROUND-LEVEL MATERIAL` and `UNSUPPORTED CHARACTER SENTENCE`. Explain the evidence limit.

**Final review**

- Distinguish recurring outcomes from design decisions or intent.
- Check whether the reader can still explain the system after setting aside the personal account.
- Distinguish what the observer knew then from what later became clear. Never add a realization to make a routine reading seem dramatic.
- Test whether a threshold crossing reflects a change in the underlying process or in how it was measured.
- Avoid giving the unit a motive. A container follows a route chosen by someone else.
- Keep physical detail only if it illustrates a documented feature of the system.
- Preserve any causal claim at the strength its evidence allows. Remove internal planning labels before handoff to readers.

The four stops for a traveling object, one personification per major section, three appearances per strand and five outcomes on the character sheet are adjustable defaults for this library.

## Quick Reference

**Key resources:**
- **[resources/posiwid-character-sheet.md](resources/posiwid-character-sheet.md)**: the eight fields in full, three filled examples across domains, the two-regime test, the reform-attempt ledger, the five-sentence billboard and its drift check
- **[resources/agency-ledger.md](resources/agency-ledger.md)**: verb classification lists, the four repairs with paired bad/good examples, the banned-construction list, causal claim typing, the responsibility-laundering reverse check
- **[resources/entry-points-and-peaks.md](resources/entry-points-and-peaks.md)**: gateway-proxy admission and capture tests, traveling-object constraints and gimmick test, instrumented threshold scene procedure, climax staging, sense-of-place extraction
- **[resources/evaluators/rubric_systemic_protagonist.json](resources/evaluators/rubric_systemic_protagonist.json)**: quality scoring

**Inputs required:**
- A researched corpus with dated artefacts (documents, readings, transcripts, filings, logs)
- The system's boundary in time and scope
- A completed evidence ledger and form triage, if available
- Charters, prospectuses, mission statements, or launch posts for the stated purpose

**Outputs produced:**
- POSIWID character sheet with citations, two-regime evidence, and the residual field
- Gap sentence (the dramatic engine) or `NO DRAMATIC ENGINE`
- Gateway roster with admission scores, deletion/ratio results, and the cast-selection disclosure
- For a traveling object, a station list and representativeness statement
- Supported threshold scenes and, where applicable, a climax type with transfer-function evidence
- Agency ledger as a binding verb-constraint sheet for the drafting stage
- Five-sentence billboard plus the drift-check diff
