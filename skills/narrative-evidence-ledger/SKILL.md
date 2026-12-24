---
name: narrative-evidence-ledger
description: Builds or audits a source ledger for nonfiction before outlining or drafting. Use to trace claims to records, assess causal language, track conflicting evidence and omissions, or prepare a handoff another reviewer can check.
---

# Narrative Evidence Ledger

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [The Ledger Columns](#the-ledger-columns)
- [Evidence Classes and Attribution Grammar](#evidence-classes-and-attribution-grammar)
- [Causal Claim Triage](#causal-claim-triage)
- [Mechanical Integrity Checks](#mechanical-integrity-checks)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Use this when the writer requests a formal evidence review and can provide the sources. For a conversation about a possible protagonist, an interview or a field note, use `story-discovery` separately. Treat story-map questions as leads. Return to the underlying authorized records for formal evidence, even when the map marks a question answered. Treat the writer's interpretation as a hypothesis to check against the records.

Use `claim-extractor` to collect assertions, `research-claim-map` to connect them to sources and `causal-inference-root-cause` if the causes need further study. Once the ledger exists, `narrative-opposition-web` checks proposed opponents. The `narrative-fidelity-audit` uses the completed ledger, `narrative-fallacy-guard` uses its causal grades and `numbers-in-narrative` uses its measurement definitions.

This skill defines the A–F evidence classes, L1–L5 causal grades, pointer schema, circular-citation check and frame lock. Other skills refer to these definitions.

## Core Principles

1. Track where the evidence came from. Use “sourced”, “class-tagged” or “re-derivable” for this work. Never claim to have verified, fact-checked, confirmed or validated the claims.
2. Define the scope of the evidence before choosing a structure. Work from findings to claims to beats.
3. Require an external source for each finding. A pointer to your own summary, notes or earlier draft fails the check.
4. Retain excluded findings in DEAD. Identify the check that excluded each one and deliver that record.
5. Match causal language to its grade. Upgrading a sequence to a mechanism requires new evidence and a new grade.
6. Use the checks to decide when to disclose uncertainty, narrow a claim or exclude it. Keep contradictory evidence visible.
7. Review omissions and the emphasis given to each finding together. An account can mislead by giving most of its attention to an exceptional case.

## Workflow

Copy this checklist and track your progress:

```
Evidence Ledger Progress:
- [ ] Step 1: Lock the frame (unit, denominator, window, boundary)
- [ ] Step 2: Record each finding with its class and source pointer
- [ ] Step 3: Triage every causal link and assign permitted verbs
- [ ] Step 4: Promote findings -> claims -> beats, one way
- [ ] Step 5: Run the mechanical integrity checks
- [ ] Step 6: Emit the handoff artefact and the gate verdict
```

**Step 1: Lock the frame**

Step 1.1: Write four lines before touching any material. UNIT: what is one row or one case? DENOMINATOR: per what? WINDOW: from when to when, and what justifies each edge? BOUNDARY: which entities are in the population, and who drew that line, you or the source?

Step 1.2: For each choice, identify one rejected alternative and explain why you rejected it.

Step 1.3: Before reviewing the sources, date and record the starting hypothesis verbatim. Compare it with the result in Step 6.

See [resources/frame-lock.md](resources/frame-lock.md) for the rate-vs-count rule, denominator-drift detection, the instrument check, and worked frame locks from three domains.

**Step 2: Record the findings**

Step 2.1: Give each finding an ID and one checkable assertion. Keep interpretation separate.

Step 2.2: Tag each with an EVIDENCE CLASS (A-F), a POINTER granular enough to re-find it, CONTESTED or UNCONTESTED, SOURCE INTEREST (who benefits from this account), and SOURCE VINTAGE (contemporaneous or retrospective, primary or secondary).

Step 2.3: Retain every sourced finding during collection. If it later fails a check, record it in DEAD and identify the failed check.

See [resources/evidence-classes.md](resources/evidence-classes.md) for the class definitions, the pointer granularity test, and the register-porting table.

**Step 3: Triage every causal link**

Step 3.1: Extract every sentence or planned link containing a causal connective, plus every juxtaposition a reader would read causally. Scan headings, captions, section breaks and chart titles, not only body sentences.

Step 3.2: Assign exactly one grade: L1 MECHANISM, L2 CORRELATION, L3 SEQUENCE, L4 ADJACENCY, L5 CONJECTURE. Record the permitted verb set with the grade.

Step 3.3: For L1, cite the record that documents how one event produced another. If only a retrospective secondary account supports the link, downgrade to L3 or L5.

See [resources/causal-triage.md](resources/causal-triage.md) for the full verb tables, the back-reference check, and system-intentionality grammar.

**Step 4: Promote, one way**

Step 4.1: For FINDING → CLAIM, record the interpretation, the population it covers and what evidence could disprove it. Keep the finding at its original level if you cannot specify a falsifier.

Step 4.2: For CLAIM → BEAT, state the prior belief someone actually held and how this claim changes it. Record its relation to the preceding beat. If the claim changes no understanding, keep it as supporting evidence.

Step 4.3: Promote items only in one direction per pass. Log any demotion in the next pass, with a reason.

See [resources/ledger-schema.md](resources/ledger-schema.md) for the field-by-field schema, the ratio check, and DEAD-column conventions.

**Step 5: Run the mechanical integrity checks**

Step 5.1: Run all six [Mechanical Integrity Checks](#mechanical-integrity-checks). Report a pass or list defects for each. Make corrections in a separate pass.

Step 5.2: Sample 10% of findings at random and re-derive each from its pointer alone, with the draft hidden. If the pointer does not independently yield the finding, the class tag is wrong.

Step 5.3: List every source item omitted from the ledger and explain each omission. Reinstate items that challenge the proposed explanation if you cannot justify excluding them.

**Step 6: Emit the handoff artefact and the gate verdict**

Step 6.1: Emit the ledger with all four columns, the frame lock, the causal grade map, the omission set, and the integrity check results.

Step 6.2: Compare the current interpretation with the dated hypothesis from Step 1.3. Explain any change. If the interpretation is unchanged, show which alternatives you tested.

Step 6.3: State the gate verdict explicitly, including the required line: "This ledger records provenance. No claim in it has been verified. Human verification status: none."

Validate using [resources/evaluators/rubric_narrative_evidence_ledger.json](resources/evaluators/rubric_narrative_evidence_ledger.json). **Minimum standard**: Average score >= 3.5.

## The Ledger Columns

| Column | Definition | Entry requires |
|--------|------------|----------------|
| FINDING | A typed fact, checkable against a source. No addressee, no interpretation. | Class, pointer, contested flag, source interest, source vintage |
| CLAIM | A finding plus an interpretive commitment that can be wrong even if the finding is right. | The leap, the population, the falsifier |
| BEAT | A claim plus a change in the reader's model of the world. | The prior belief overturned, the relation to the previous beat |
| DEAD | A preserved record of each excluded item. | Check that ruled it out, date, DID-NOT-SUPPORT or CONTRADICTED |

**Referential integrity.** Every beat cites at least one claim. Every claim cites at least one finding. Every finding points to a specific external source location such as a row range, page, commit hash or transcript timestamp.

**Ratio check.** If beats outnumber claims, check that each beat has an argument. If findings greatly outnumber claims, identify observations still to interpret. If claims outnumber findings, check for unsupported assertions.

**Exclusions.** Use DID-NOT-SUPPORT when the evidence is insufficient, for instance when too few records remain after correcting a denominator. Use CONTRADICTED when another source establishes the opposite.

## Evidence Classes and Attribution Grammar

| Class | What it is | Default attribution level |
|-------|-----------|---------------------------|
| A | Primary artefact: filing, contract, dataset, log, transcript, commit, instrument reading | L0 if uncontested and covered by a methods note; L1 if consequential |
| B | First-person testimony about own experience | L2 epistemic verb; L3 if self-serving or contested |
| C | Second-hand testimony about someone else's experience | L3 mandatory, plus explicit distance |
| D | Secondary reporting: another account of the events | L3 mandatory, plus a flag that the underlying source was not obtained. Never L0 or L1 |
| E | Analyst or agent inference | L5-adjacent marking. Never presented as a finding |
| F | Unsourced | Cannot enter the ledger. Delete, or convert to an open research question |

**Attribution levels** describe how the reader learns the source of a statement. Score causal support separately, even where the level numbers coincide.

- **L0** allows an unmarked assertion covered by a methods note.
- **L1** names the record in the sentence, such as a dated incident report.
- **L2** identifies a recollection, estimate or projection.
- **L3** explicitly attributes the account to a named source.
- **L4** requires both sources and both values in one sentence for contested findings.
- **L5** states what remains uncertain.
- **L6** provides a methods section for routine sourcing.

**Hypothetical example.** Carrier filings show Vancouver calls rose 34% from January to April (F-112, class A). Two operators named congestion in their rerouting notices (F-118, class A). The records leave the other operators' reasons unknown (attribution L5). A claim that congestion forced all rerouting would exceed the evidence.

**Reporting threshold.** If more than roughly one sentence in four needs attribution level L3 or above, seek stronger sources. Preserve the necessary attributions. This threshold is a local default.

**Audience.** Make the evidentiary status visible in the conventions of the field. Use figures with units and dates, footnote markers, named instruments or commit references as appropriate.

## Causal Claim Triage

| Grade | Established | Permitted verbs | Banned |
|-------|-------------|-----------------|--------|
| L1 MECHANISM | The linking step itself is documented: memo, contract, physical process, accounting identity, code path, executed decision | caused, forced, triggered, led to, because, resulted in | - |
| L2 CORRELATION | Quantitative co-movement documented, mechanism absent | moved with, tracked, accompanied, coincided with | because, drove, forced |
| L3 SEQUENCE | Only temporal order established, both dates known | then, afterwards, in the following quarter, subsequently | every causal connective |
| L4 ADJACENCY | Co-present in time or space, no link established | (separate them in the text) or an inline disclaimer: "the two were concurrent; no link is documented" | any verb joining them |
| L5 CONJECTURE | The analyst's inference, no source | must carry an inference marker: "the most plausible reading is", "no source says why, but" | may never occupy a thesis, climax, or revelation slot |

**L1 requires a source for the mechanism.** Two dated events alone support L3. A retrospective secondary account cannot establish an L1 link.

**Hypothetical example.** Accuracy rose 3.1 points after the training run added an auxiliary loss (F-44). The same commit made three other changes (F-45 to F-47). No ablation isolates the loss, so the record supports a sequence (L3).

**Revision check.** Record the grade with each edit to a causal verb. After each revision, extract the verbs again and compare them with the grade map. Replacing “then” with “which forced” changes a sequence into a causal claim and requires evidence of the mechanism.

**System protagonists.** Identify the actors who decided or the mechanisms that produced the result. Label the evidence for the system's apparent objective as documented incentives, a stated strategy in organizational records, or revealed preferences in prices, allocations or spending. Avoid attributing private thoughts to markets, protocols, institutions or codebases.

## Mechanical Integrity Checks

Run all six checks. Identify any check that requires further source review.

1. **Circular citation.** Follow each pointer to the underlying record. A pointer to your summaries, notes, prior drafts or another agent's output is a hard failure.
2. **Class F sweep**: zero findings may sit at class F when the ledger is handed off.
3. **Pointer granularity**: "the 10-K" fails; "FY2023 Form 10-K, p.47, Risk Factors" passes. "The logs" fails; "app-server.log, 2024-03-11 02:14:07Z" passes.
4. **Grade-verb match**: re-extract every causal verb and confirm it sits inside its grade's permitted set.
5. **Instrument check on every discontinuity**: for any finding that a measure changed, ask whether the world changed or the measurement changed. Enumerate definitional revisions, coverage changes, methodology restatements, reporting lags, entity or boundary changes. Unresolved, the finding goes to DEAD; if the instrument change is real, the instrument change is the finding.
6. **Anachronism flag**: flag any category, metric, or moral frame used in the ledger that did not exist at the time described. Say so in the text. This is the narrow checkable operation; do not encode a general position on applying present-day categories to the past.

## Guardrails

**Requirements:**
1. **Never claim verification**: the handoff must state that provenance was tracked and nothing was verified. If a human verified some subset, name that subset and who did it.
2. Reopen the ledger after any change to the unit, denominator, window or boundary. Log the revision and its reason.
3. Deliver the DEAD column and omission set.
4. Place any inference or uncertainty within two sentences of the relevant claim in the body, with equal prominence. Preserve that disclosure through later revisions.
5. For each major outcome, record the strongest case that a person's choice affected it. Explain the evidence for accepting or rejecting that interpretation.
6. Limit hedges, uncertainty declarations and disclosure sentences to roughly three per 1,000 words of finished prose by default. If the argument requires more, reconsider the structure. Preserve necessary qualifications.
7. When the proposed account portrays a named person or active institution adversely, flag the issue for a human decision. Leave it unresolved pending review.

**Final review**

- Check that every cited source supports the precise finding. Use the independent 10% sample to test this.
- Read the exclusions together. Several individually reasonable cuts could hide the only failed attempt or dissenting witness.
- Check that a reader can find the strongest counterevidence and distinguish an inference from an observation.
- If no gaps or exclusions appear, check the source coverage and the tests you ran. Report what you find without adding artificial gaps.

**Attribution.** This library defines the A–F evidence classes and L1–L5 causal grades. Process tracing supplies the straw, hoop and smoking-gun test names. The one-in-four attribution threshold, three disclosures per 1,000 words, 10% sample and five-record thin-support threshold are adjustable local defaults. Record any changes to them.

## Quick Reference

**Key resources:**
- **[resources/ledger-schema.md](resources/ledger-schema.md)**: field-by-field schema for all four columns, promotion and demotion rules, referential integrity, DEAD conventions, worked ledger extracts
- **[resources/evidence-classes.md](resources/evidence-classes.md)**: class A-F definitions with domain examples, pointer granularity tests, source-interest and vintage annotation, the full evidence-class to attribution-grammar decision table, register porting
- **[resources/causal-triage.md](resources/causal-triage.md)**: L1-L5 verb tables, the back-reference check procedure, scan targets beyond body text, system-intentionality grammar, counterfactual admissibility
- **[resources/frame-lock.md](resources/frame-lock.md)**: unit/denominator/window/boundary procedure, rejected-alternative record, denominator drift, the instrument check, the seven metamorphic transforms
- **[resources/evaluators/rubric_narrative_evidence_ledger.json](resources/evaluators/rubric_narrative_evidence_ledger.json)**: quality scoring

**Inputs required:**
- The research corpus, with source artefacts reachable (not summaries of them)
- The intended protagonist, if known: a person, or a system such as a market, protocol, institution, codebase, or supply chain
- The starting hypothesis, written down and dated before analysis

**Outputs produced:**
- Frame lock: unit, denominator, window, boundary, each with one rejected alternative and reason
- Four-column ledger with referential integrity satisfied
- Causal grade map: every link graded L1-L5 with its permitted verb set
- DEAD column, typed DID-NOT-SUPPORT vs CONTRADICTED
- Omission set with a written reason per omitted corpus item
- Integrity check results, including the circular-citation verdict
- Hypothesis diff and the explicit no-verification statement
