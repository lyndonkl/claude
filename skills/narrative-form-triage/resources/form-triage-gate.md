# Form Triage Gate: Full Procedure

Reference matter for `narrative-form-triage`. The SKILL.md body holds the gate and the selection table. This file holds the worked runs, the protocols, and the contract template.

## Contents
- [Attribution notes](#attribution-notes)
- [The six questions, with evidence tests](#the-six-questions-with-evidence-tests)
- [Three worked triage runs](#three-worked-triage-runs)
- [ABT development card](#abt-development-card)
- [Handling DHY material](#handling-dhy-material)
- [Thesis vs theme adjudication](#thesis-vs-theme-adjudication)
- [Opponent warrant tiers](#opponent-warrant-tiers)
- [Empty Slot Protocol](#empty-slot-protocol)
- [The refusal catalogue](#the-refusal-catalogue)
- [Spine contract template](#spine-contract-template)
- [Pre-ship gate](#pre-ship-gate)

## Attribution notes

Carry these into any output that names a source.

- **Hart.** Chapters 11–13 of *Storycraft* discuss story narratives, explanatory narratives and other forms. In [his interview on narrative forms](https://niemanstoryboard.org/2011/10/20/jack-hart-storycraft-narrative-nonfiction-interview/), Hart describes the risk of imposing an arc on explanatory material. The six questions here are this library's production criteria.
- **The Oregon Method.** This retrospective label describes Hart's newsroom coaching. The practices include story conferences, discussing the theme before drafting, working with an editor on structure and revising structure before sentences. Attribute specifics to their sources.
- **SCAM (Setting, Character, Action, Meaning) is not Hart's acronym.** It comes from journalism pedagogy at Dynamics of Writing. It is compatible with Hart's scene chapter. Do not attribute it to him.
- **Numeric thresholds here are derived defaults.** Three scenes minimum at question 4, three paragraphs of undramatized evidence, five or six paragraphs to the nut graf, 3-5 nodes in a gathering, one screen to the governing thought. These are tunable operating defaults for mechanization. They are not published figures from any of the named authors.
- **ABT and the Narrative Spectrum** are Randy Olson's. **Pyramid and SCQA** are Barbara Minto's. **OCAR, LDR and ABDCE** are Joshua Schimel's. **The sparkline** is Nancy Duarte's. **The five-slot strategic narrative** is Andy Raskin's. **Martini glass, interactive slideshow and drill-down** are Segel and Heer's. **PR/FAQ** is Amazon's, documented by Bryar and Carr.

## The six questions, with evidence tests

Each question takes YES-with-citation or NO. An uncited YES is a NO. Apply the ordered scoring in SKILL.md: explanatory form requires Q1/Q3/Q4, not a documented want; a discontinuous sequence qualifies as a gathering only with independently evidenced nodes and their shared mechanism. Otherwise refuse narration.

**Q1. A single continuous entity whose state is tracked start to finish?**
A person or system can qualify. Check whether the same subject appears at both ends and whether the intervening actions connect. A receipt, book or print order can help trace a process. Verify the record through each change of hands. Distinguish following one instance from claiming it represents the whole system.

**Q2. Does the entity want something specific and reachable, documented?**
The failure is reading the want backward from the outcome. Ask: what dated source, written before the outcome, states the goal? A strategy memo, a filing, a design doc, a commit message, an interview given at the time. For a system subject, "want" is remapped to a design objective or an equilibrium, and it still needs a source.

**Q3. A dated, sourced rupture of the status quo?**
Record the dates of the event, the first report of its significance, the outcome and the source you cite. If the first interpretation appeared after the outcome, tag it RETROSPECTIVE-ONLY. Look for two other events from the same period someone might have selected given a different outcome. If you cannot find two, report the limits of the search.

Disclose RETROSPECTIVE-ONLY interpretations. For instance, gradual changes in costs may become apparent only later. Qualify the causal language or explain in the body when the significance became clear. Apply the evidence ledger's causal grades throughout.

**Q4. Does the sequence include at least three documented moments we can reconstruct?**
Each needs a place, a time, named participants and documented actions. Meeting minutes with those details and a recorded vote may qualify. A filing that says the team debated a tradeoff leaves the scene undetermined. If the minimum is unmet, assess other forms.

**Q5. An evidenced point of insight?**
Identify what a participant came to understand. Cite the behavior that changed afterward. An analyst's interpretation, a large number or the latest development alone cannot establish this.

If no row qualifies, record NO POINT OF INSIGHT and rerun the ordered form rules. Explanatory narrative is available only if its action-line prerequisites hold; otherwise test the gathering route or refuse narration.

**Q6. Did the complication reach a resolution?**
Describe the new stable state. If the situation is ongoing, make that clear. If the outcome is unknown, record what would establish it.

**A practical resolution without evidence of insight.** Suppose an exhibitor turns a stand around and all six titles become visible. This satisfies Q6 for a question about visibility. It supplies no evidence of a new belief. Keep Q5 at NO unless the sources establish one.

**When all six pass.** Imagine a print shop’s dated records establish a deadline, a delayed proof, three connected actions, a planner’s revised understanding and changed schedule, and a completed order. For a question about meeting the deadline, consider the story. For a question about why binding runs in batches, verify the shop’s scheduling rule and use the actions to explain it. In the second case keep `failing_questions` empty. Explain the purpose in `downgrade_reason` and use an empty `research_requests` array if no gaps remain. The earlier contradiction test and all evidence checks still apply.

## Three worked triage runs

These examples use hypothetical records to illustrate scoring. In a live assessment, cite the actual source for each YES.

**Run A — a market history (semiconductor capacity, 2019-2024).**
Q1 YES: a single fab's capacity, tracked quarterly, sourced to filings. Q2 NO: the fab operator's "want" appears only in retrospective analyst commentary; contemporaneous filings state capital plans, not goals. Q3 YES: an export-control rule with a date and a text. Q4 YES: eleven dated events, four with named participants and recorded actions. Q5 NO: no source shows any participant's model being falsified and their behavior changing. Q6 NO: ongoing.
→ **EXPLANATORY NARRATIVE**, failing 2, 5, 6. The capacity timeline supports the explanatory form. Following one wafer through the system would require additional evidence at four stops and a check of how typical the path is. Use the documented capacity changes or choose the analytical pyramid if they cannot carry the explanation.

**Run B — an ML research writeup.**
Q1 YES. One model family appears across six runs. Q2 YES. An earlier proposal records the objective. Q3 YES. A log records divergence on run 4. Q4 NO. Only two moments have named participants and recorded actions. Q5 NO. No record shows what participants learned or changed. Q6 NO. The notes end before the problem is settled.

**DO NOT NARRATE** with 4, 5 and 6 missing. No set of 3–5 documented local sequences shares a mechanism. Use OCAR mapped to IMRaD and open with one concrete observation.

**Run C — a supply-chain incident review.**
Q1 YES. The incident log tracks one shift supervisor. Q2 YES. Her shift plan names the target temperature. Q3 YES. The alarm log records the first discrepancy. Q4 YES. The logs document six responses across four sites. Q5 YES. Her incident report explains why she stopped trusting the sensor. The log records the procedure she changed that night. Q6 YES. A later inspection confirms the revised procedure remains in force.

**STORY NARRATIVE** passes the six questions. Check the intended structure separately. Calibration drift is an environmental constraint. The record lacks a documented opponent, so the Truby option fails its additional test. Return to selection and record the missing evidence. Limit any causal language to what the logs establish.

## ABT development card

Fill in this order. Every slot cites the corpus.

| Slot | Contents | Test |
|------|----------|------|
| BUT (first) | The single contradiction | Is there exactly one? Two that will not collapse = DHY |
| BUT, level check | Proximate harm, or the condition that permits it? | Pick the level where the THEREFORE is actionable |
| BUT, blocker check | Why has this not already been solved? | The answer is usually the real BUT |
| AND, ordinary world | Uncontested status quo | Could the reader have written this sentence? |
| AND, stakes | A number, a dollar figure, or a named consequence | Never "X is important" |
| THEREFORE | The consequence that follows from BUT | Does it follow from the BUT, or from what you wanted to recommend anyway? |

Then two whole-sentence checks:
- **WHAT before HOW.** Right: "the reserve is now severely degraded, after fifty years of clearing, pollution and parcel sales." Wrong: "over fifty years, trees were cleared, pollution rose and parcels were sold, leaving the reserve degraded."
- **Dobzhansky check.** "Nothing in [domain] makes sense except in the light of [one mechanism]." If blank two needs an "and," you have two narratives. Also state one thing blank two does *not* explain, and name the second-best lens you rejected. The test rewards a single lens, so it will over-fit genuinely multi-causal material and produce a confident, elegant, wrong explanation.

**AAA output template:** "This material contains no contradiction. It is [n] independent findings with no causal chain between them. A narrative arc would fabricate the chain. Recommended form: pyramid, inductive grouping, key line of [n] items."

## Handling DHY material

Independent contradictions may indicate separate questions or multiple causes. Record each before selecting a structure.

Choose one:
1. **Split into separate deliverables.** Preferred when both contradictions have full evidence.
2. **Elect one spine, demote the rest to an appendix**, with a named set-aside note in the body: "A second contradiction runs through this material — [X]. It is set aside here because [reason], and treated in [location]."
3. **Switch to taxonomy**, which does not require a single spine.

Never reduce silently. The set-aside log is a required contract field.

## Thesis vs theme adjudication

Write the organizing idea as one sentence, then apply the falsifiability test.

- **Falsifiable → thesis.** Route to pyramid, OCAR, PR/FAQ or SCQA. State it early and plainly. Defend it with evidence that is mutually exclusive and collectively exhaustive. Cap at three take-home messages, each one sentence.
- **A claim about meaning or value → theme.** For example, consider the value of taking responsibility for a stranger. In a story, let the reader infer that value from what a person does and what follows.
- **Both present → nest.** Thesis goes in the nut graf or the governing thought, stated. Theme stays implicit in the scenes and in what the ending chooses to end on.

Check whether the draft tells readers what judgment to make about the events or leaves them guessing what analytical claim to assess. Give them room to interpret a theme and enough information to test a thesis.

For a story, start with a private working statement. Try `[NOUN] [TRANSITIVE VERB] [NOUN]`. Generalize beyond proper names and preserve necessary qualifications. Build the chronology independently, including contrary events. Only then decide whether the statement belongs in the formal plan. If the record points elsewhere, revisit the reading with the writer.

## Opponent warrant tiers

Require three independent kinds of evidence for any antagonist.

| Evidence | What it looks like |
|----------|-------------------|
| Competition | Both parties sought the same scarce object at overlapping times, documented |
| Awareness | Each party knew of the other: a memo, filing, earnings call, commit message, interview |
| Directed action | At least one action by A that the record shows was taken *because of* B, sourced |

- **3 of 3 = opponent.** Permitted verbs: target, counter, retaliate, undercut.
- **2 of 3 = rival.** Permitted verbs: compete with, gain share against.
- **1 or 0 = environmental pressure.** Permitted verbs: coincide with, constrain, be present during. No transitive verbs of intent.

For a system subject, the opponent slot takes a named force with a documented mechanism: a binding constraint, a regulatory regime, a physical limit, a countervailing incentive. Ban "the market wanted," "the industry decided," "physics fought back" unless the sentence immediately cashes the phrase out into the mechanism.

If nothing reaches 2 of 3, leave the slot empty and say so: "No adversary appears in the record; the binding constraint was X."

## Empty Slot Protocol

A slot with zero evidence and no candidate event. Choose in this order.

**MOVE 1 (default) — declare the absence in the body.** "No source records what was decided in that room." "The record is silent on why the threshold was set at 40%." A named absence is a legitimate narrative beat. It creates tension rather than destroying it.

**MOVE 2 — downgrade and substitute.** Use the best-documented adjacent event and reduce its structural weight in the same sentence: "the nearest thing to a turning point in the record is X, though nobody at the time treated it as one."

**MOVE 3 — change the architecture.** Two or more major slots empty means the material does not have this shape. Re-run selection over structures that do not require the missing slots: chronicle, braided comparison, taxonomy, single-question investigation.

Never fill an empty slot with invented detail, even when labelled illustrative. Allow at most one explicitly disclosed inference per piece and none at the climax.

Record each empty slot and the action you chose in the handoff. Keep disclosures in the body within two sentences of the claim and with the same prominence. Mark them for preservation during revision.

## The refusal catalogue

Each of these is a complete, successful output.

1. Refuse a story arc when the corpus contains no documented desire for the proposed protagonist. Report the absence. Do not infer motive.
2. Refuse a story arc when the proposed opponent is a real named party whose intent is not documented. Substitute a constraint, an incentive or a status quo.
3. Refuse to fill an empty template slot from outside the corpus.
4. Keep the working theme in the plan. Let readers infer it from the story. If the piece also makes a testable argument, identify and support that thesis explicitly.
5. Refuse to withhold a thesis. Withholding a falsifiable claim for suspense in analytical material is a defect.
6. Refuse to reduce multi-causal material to one mechanism without disclosing what was set aside.
7. Refuse to open with an anecdote whose position in the distribution is unknown.
8. Refuse to change spine mid-draft. Escalate for an explicit restart with a logged reason.
9. Refuse to declare the plan finished when the read-through test fails, regardless of prose quality.
10. Refuse to discard contradicting evidence silently. Evidence that merely fails to support may be pruned. Evidence that contradicts must be surfaced.

For each refusal, identify the strongest case for a participant's influence on the outcome. Explain which evidence led you to reject that interpretation. Consider individual decisions alongside chance and structural constraints.

## Spine contract template

```
SPINE CONTRACT — [deliverable name] — [date] — FROZEN

FORM:              [STORY NARRATIVE | EXPLANATORY NARRATIVE | MULTI-NODE GATHERING | DO NOT NARRATE]
FAILING QUESTIONS: [numbers, or "none"]
ABT:               "___ AND ___, BUT ___, THEREFORE ___"
                   AND cite: [ref]  BUT cite: [ref]  THEREFORE cite: [ref]
                   [or: NO BUT IN MATERIAL — spectrum band AAA]
STRUCTURE:         [name]
RUNNER-UP:         [name] — lost because [reason]
THESIS OR THEME:   [thesis | theme] — "[the sentence]" — [stated early | never stated]
BOREDOM BUDGET:    The reader is permitted to be bored in [zone] and nowhere else.
NESTING:           [scenes nested inside explanatory spine at depth n | one nut graf, at para n | none]
OPENING CASE:      [what] — distribution position: [median | tail | unique]
EMPTY SLOTS:       [slot] → [MOVE 1 | MOVE 2 | MOVE 3]
SET ASIDE:         [contradiction or evidence dropped] — because [reason] — [contradicting | not-supporting]
AGENCY READING:    Strongest agency-based account considered: [___]. Not adopted because [___].
ATTRIBUTION:       [named sources used, with the caveats from this file]
```

## Pre-ship gate

Run before the contract leaves triage. Assume a specialist has already published a demolition; what did they find?

- Would this explanation have made the outcome predictable in advance? If not, is the piece labelled description rather than explanation?
- What selection rule produced this corpus? Is it survival? Is that said in the text?
- Name two entities that took the same actions and did not get the same outcome. Are they in the plan?
- Which corpus items appear nowhere in the plan, and why? An omission that would weaken the spine, with no justification, is a cherry-pick.
- Which claim gets the most words relative to its evidence? Which best-evidenced driver gets the fewest? Was it suppressed by the arc?
- What assumption would change the conclusion if it were false? State that assumption and its consequences in the body.
- Does every opponent have 3-of-3 or 2-of-3 warrant, and do the verbs match the tier?
- Does any real person think, feel, believe, worry or intend anything without a sourced statement that they did?
- Are all disclosures in the body, within two sentences of the claim, in the same register?
- Count hedges, contingency notes and disclosures per thousand words. If the count exceeds the budget, reconsider the structure.
- Read only the headlines in sequence. Do they alone tell a complete argument? Headings that are labels ("Background," "Analysis," "Findings") mean the grouping failed.
