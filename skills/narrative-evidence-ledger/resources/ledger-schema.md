# Ledger Schema

Deliver all four columns. FINDING, CLAIM and BEAT document how an observation supports an interpretation and changes the reader's understanding. DEAD records exclusions.

## Table of Contents
- [Why four columns](#why-four-columns)
- [FINDING schema](#finding-schema)
- [CLAIM schema](#claim-schema)
- [BEAT schema](#beat-schema)
- [DEAD schema](#dead-schema)
- [Promotion rules](#promotion-rules)
- [Referential integrity](#referential-integrity)
- [The ratio check](#the-ratio-check)
- [The omission set](#the-omission-set)
- [Worked ledger extracts](#worked-ledger-extracts)
- [Handoff artefact](#handoff-artefact)

## Why four columns

Keep the source observation, your interpretation and its consequence for the reader distinct. A source can establish the observation while leaving the interpretation uncertain.

**Example from published reporting.** In [Stuart Tomlinson's account of a crash](https://press.uchicago.edu/books/hart/Tomlinson.html), locate the passage where McGowan asks the driver about sirens. The published report supports a finding that Tomlinson describes the question (class D for reconstructing the rescue, absent the interview). The question alone cannot establish what the driver heard. For that claim, look for her own recollection. Until then, record the missing evidence as a reporting question.

Before promoting a claim to a beat, identify the prior belief it changes. A supporting detail may help the reader understand the claim without changing that belief.

## FINDING schema

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | Stable, e.g. `F-112`. Never reused after a kill. |
| `statement` | yes | One verifiable assertion. No addressee, no interpretation, no so-what. |
| `evidence_class` | yes | A-F. See [evidence-classes.md](evidence-classes.md). |
| `pointer` | yes | Granular enough to re-find without the draft in hand. |
| `contested` | yes | If two sources conflict, keep BOTH values. Do not resolve by picking the better-sounding one. |
| `source_interest` | yes | Who benefits from this account being believed? "None identified" is an answer; blank is not. |
| `source_vintage` | yes | `contemporaneous-primary` / `contemporaneous-secondary` / `retrospective-primary` / `retrospective-secondary`. |
| `support_n` | when quantitative | How many underlying records, respondents, runs, or incidents. Thin support is a veto trigger. |
| `derived` | when quantitative | Observed vs computed. A fitted slope and a raw reading are not the same object. |
| `precision` | when quantitative or dated | The precision the source actually carries. "In the spring" is not "on a Tuesday in April". |
| `anachronism_flag` | when applicable | The statement uses a category, metric, or moral frame that did not exist at the time described. |

Use `source_vintage` to distinguish accounts made during events from later interpretations. Authors writing after the outcome may select evidence in hindsight. A `retrospective-secondary` finding cannot support an L1 MECHANISM grade.

Record `source_interest` independently. For example, a vendor may have published a benchmark before the outcome and still have had an incentive to favor its product.

## CLAIM schema

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | e.g. `C-14`. |
| `statement` | yes | The interpretive commitment. |
| `findings` | yes | >= 1 finding ID. |
| `leap` | yes | The interpretive step being taken, stated as a step. "From: three fabs reported X. To: the cohort as a whole did X." |
| `population` | yes | Named precisely. Not "companies" — "the eleven firms in the 2019 cohort that filed in both years". |
| `falsifier` | yes | What evidence would make this false. A claim with no falsifier is not a claim; send it back to FINDING or delete it. |
| `causal_grade` | when the claim asserts a link | L1-L5. See [causal-triage.md](causal-triage.md). |
| `agency_alternative` | for outcome claims | The strongest reading that attributes the outcome to skill, intent, or decision, and why it was or was not adopted. |

Use `agency_alternative` to check whether the account overlooks a consequential decision by attributing the entire outcome to circumstances or chance.

## BEAT schema

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | e.g. `B-3`. |
| `claims` | yes | >= 1 claim ID. |
| `prior_overturned` | yes | The belief this beat changes, phrased as a sentence someone actually held. "Readers assume outages cluster around deploys." |
| `relation_to_previous` | yes | One of: similarity, elaboration (shrink the scope), generalization (enlarge the scope), contrast, temporal, cause-effect. |
| `mechanism_argument` | when relation is cause-effect | A separate paragraph resting on something other than the data: an institutional fact, a physical constraint, a documented decision. No mechanism, no cause-effect label. |

**Cause-effect is rare in practice and over-produced by models.** In a labelled corpus of 4,186 story pieces from 230 professional data videos, the six relations occurred at roughly: elaboration 34%, similarity 32%, generalization 12%, contrast 10%, temporal 8%, cause-effect 5%. Cause-effect is the rarest and the most attractive, because causal prose reads as the most satisfying and the most confident. Cap it near the observed baseline and audit the mix. The failure is invisible to fact-checking: every individual finding is true and the sequence is false.

**Recontextualisation test**: for each beat, write one sentence stating what the reader believed after the previous beat that this one changes. If that sentence is empty, this is supporting evidence attached to an existing beat, not a beat of its own.

## DEAD schema

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | The original finding or claim ID, preserved. |
| `killed_by` | yes | The specific veto, check, or transform. "Thin-support veto, support_n = 3" not "weak". |
| `date` | yes | When. Order matters when reconstructing why the piece looks as it does. |
| `verdict` | yes | `DID-NOT-SUPPORT` or `CONTRADICTED`. |
| `original_pointer` | yes | Preserve the source location so a reviewer can check the exclusion. |

Use DID-NOT-SUPPORT for insufficient evidence, an unresolved measurement change or a result sensitive to a reasonable transformation. Use CONTRADICTED when a source establishes the opposite. Preserve this distinction in later reviews.

Compare DEAD and the omission set. If every failed attempt has been excluded, examine the pattern even if each exclusion seemed reasonable on its own.

## Promotion rules

1. Nothing moves right without an explicit promotion step and a written justification.
2. Promotion is one-way per pass. Nothing may be promoted and then demoted inside a single revision, or the ledger stops tracking anything. Demotion happens in the next pass, logged, with a reason.
3. A claim with no falsifier goes back to FINDING or is deleted.
4. A beat that overturns nothing becomes supporting evidence under an existing beat.
5. Preserve excluded items in DEAD immediately. Demotion applies to items still under consideration.

## Referential integrity

- Every beat cites >= 1 claim.
- Every claim cites >= 1 finding.
- Every finding cites an external data location: table and row range, document and page, commit hash, transcript timestamp, instrument log line, URL plus retrieval date.
- No pointer resolves into this pipeline's own outputs. See the circular-citation check in the main skill.

Check this mechanically by walking the graph. A dangling reference is a defect regardless of how good the sentence reads.

## The ratio check

| Observation | What to check |
|-------------|---------------|
| Beats > claims | Does each beat have a claim? |
| Findings vastly exceed claims | Are any findings still waiting for interpretation? |
| Claims exceed findings | Which claims share evidence, and does that evidence support each? |
| Zero DEAD entries | Were the exclusion checks run and recorded? |
| Zero omissions | Does an independent inventory show every source accounted for? |

## The omission set

After the ledger is built, list every corpus item that appears nowhere in it. For each, write one sentence saying why. Then apply the rule: any item that would weaken the emerging spine and lacks a written reason is a cherry-pick and must be reinstated.

Read the set of omissions for patterns. A timeline may make results look consistently favorable if all the losing quarters were omitted.

## Worked ledger extracts

These hypothetical records illustrate individual fields. A complete handoff requires all the fields above.

### Post-mortem domain

```
F-208  statement: The first alert fired at 02:14:07Z on 2024-03-11.
       class: A  pointer: app-server.log line 88214, retrieved 2024-03-14
       contested: no  source_interest: none identified
       source_vintage: contemporaneous-primary  precision: second

F-209  statement: The on-call engineer acknowledged the page at 02:31Z.
       class: A  pointer: PagerDuty incident 44192, ack event
       source_vintage: contemporaneous-primary

F-210  statement: The retro document states the delay was caused by a
       misconfigured escalation policy.
       class: D  pointer: retro-2024-03-11.md, "Root cause", authored 2024-03-19
       source_vintage: retrospective-secondary
       NOTE: cannot support an L1 grade for the escalation link.

F-211  statement: The escalation policy set a five-minute acknowledgement target.
       class: A  pointer: policy edition 2024-02-01, section 3
       source_vintage: contemporaneous-primary

C-31   statement: Acknowledgement latency in this incident exceeded the
       team's own 5-minute target.
       findings: F-208, F-209, F-211
       leap: from two timestamps to a comparison against a stated target
       population: this incident only; no claim about the incident population
       falsifier: a target document dated before 2024-03-11 specifying a
       different threshold
       causal_grade: n/a (no link asserted)

DEAD   C-33  statement: Escalation misconfiguration caused the delay.
       killed_by: L1 downgrade — only source is F-210, retrospective-secondary
       verdict: DID-NOT-SUPPORT
       note: re-enters as an L3 SEQUENCE claim, or as an L5 marked inference.
```

### Market-history domain

```
F-401  statement: Reported industry shipments fell 22% between Q2 and Q3 1997.
       class: A  pointer: association annual report 1998, table 4, p.31
       support_n: 14 reporting members  derived: observed
       source_interest: the association's members set the reporting standard
       source_vintage: contemporaneous-primary

F-402  statement: The association changed its member reporting definition in
       Q3 1997 to exclude re-exports.
       class: A  pointer: association annual report 1998, methodology note, p.62
       source_vintage: contemporaneous-primary

DEAD   C-77  statement: Industry demand collapsed in Q3 1997.
       killed_by: instrument check — F-402 establishes a definitional revision
       coincident with the discontinuity; no re-baselined series available
       verdict: DID-NOT-SUPPORT
       note: the definitional change is itself the finding. Narrate the
       instrument change, or obtain a consistent series.
```

### Biography domain

```
F-115  statement: She wrote in a letter dated 12 June 1953 that she expected
       the appointment to be refused.
       class: A  pointer: papers, box 4, folder 9, letter to her sister
       source_vintage: contemporaneous-primary

C-08   statement: She anticipated the refusal before it arrived.
       findings: F-115
       leap: from one written statement to a mental state at that date
       population: this individual, June 1953
       falsifier: a contemporaneous document showing she made commitments
       inconsistent with expecting refusal
       causal_grade: n/a

DEAD   C-09  statement: The refusal was the turning point of her career.
       killed_by: retrospective-only — the earliest source treating this event
       as consequential postdates the outcome by 22 years
       verdict: DID-NOT-SUPPORT
       note: may return as an L5 marked inference, never in a climax slot.
```

## Handoff artefact

The artefact both macro and micro narrative agents consume contains, in this order:

1. **Frame lock**: unit, denominator, window, boundary; one rejected alternative and reason for each.
2. **Starting hypothesis**, dated, plus the diff against the current reading.
3. **Ledger**: FINDING, CLAIM, BEAT columns with referential integrity satisfied.
4. **Causal grade map**: every link, its grade, its permitted verb set.
5. **DEAD column**, typed.
6. **Omission set** with a reason per item.
7. **Integrity check results**, including the circular-citation verdict.
8. **The no-verification statement**, verbatim: "This ledger records provenance. No claim in it has been verified. Human verification status: none."

If a person verified some claims, identify the subset and reviewer separately. Describe the ledger's work as sourcing.
