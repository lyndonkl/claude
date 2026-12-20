---
name: prose-force-and-rhythm
description: Reviews a draft in separate passes for structure, verbs, brevity, clarity, rhythm, concrete detail, voice and mechanics, then checks for formulaic language. Use for line editing or diagnosing dense, wordy or repetitive prose while preserving the writer's voice and the strength of each claim.
---

# Prose force and rhythm

A reader should be able to tell who did what, why a detail matters and how certain the writer can be. A stronger verb can imply a cause the reporting never established. A shorter sentence can omit the condition that made a claim accurate. Check meaning after each edit.

**For coaching**, address the specific question in chat. Identify the phrase or rhythm at issue and describe its effect. If the writer needs to choose between two effects, ask one question and wait. Leave the wording to the writer. Do not create files, draft alternatives or start the full edit.

**For a full edit**, use the draft, audience, register, risk class and sources behind the claims. Follow the caller's editing permissions. Work through each pass separately and in order. Record what each pass changed and what it left to another pass. For a lighter review, `writing-revision` offers a shorter procedure.

The first nine passes adapt the topics of chapters 3–11 in Jack Hart's [*Wordcraft*](https://press.uchicago.edu/ucp/books/book/chicago/W/bo68083988.html). The exact procedure, thresholds, claim checks and tenth pass are library conventions.

## Before editing

1. Declare the register (analytical, explanatory or narrative), intended audience and risk class. Medical, legal, financial, safety and scientific material is HIGH. Use LOW for ordinary low-stakes material. Both classes require the same factual care.
2. Copy and adapt the [rhythm settings](resources/rhythm-diagnostics.md#config-block). State in the report that the thresholds are adjustable local defaults. Record any changes.
3. Make a [claim ledger](resources/claim-strength-ledger.md). For every sentence containing a claim, record its ID, source, strength level and the exact words expressing that strength. If the evidence is missing, identify the gap. Preserve attribution, scope, timing, units and uncertainty.

## The ten passes

Use the [pass guide](resources/pass-playbook.md) for techniques and examples. Each pass addresses only its own class of edits. For an issue beyond its scope, record the defect, its true class, why this pass cannot fix it and who can. Return the issue to the caller. A pass can find no problems.

1. **Structure.** Is each paragraph in the right place? Does each section advance the central claim? Describe proposed moves for the writer or `writing-structure-planner`. Leave the order and wording intact. Stop a HIGH-risk run on unresolved structural problems. On LOW-risk work, include them in the report and continue.
2. **Force.** Examine the subject and main verb in each sentence. Check forms of “to be,” verbs such as “make” attached to abstract nouns, nominalizations, empty openings and clusters of nouns ending in similar suffixes. Name the person acting when documented. If an alert was silenced and the log does not say by whom, keep the passive and record the missing actor. Describe systems through observable states and changes.
3. **Brevity.** Remove redundancy and unnecessary List A expressions. Protect List B. For each sentence over 30 words, try a 20-word version. Accept it only if every proposition and qualification survives. Record the percentage cut. If repetition obscures a missing source, flag it.
4. **Clarity.** Can the intended reader understand the sentence on one reading? Split ideas or identify a missing concrete referent from the sources. Preserve precise terminology. Record every split in a clarity split log. Ask for an example or consult `ladder-of-abstraction` when an explanation lacks one.
5. **Rhythm.** Inspect sentence lengths, clause patterns, openings and the emphasis placed on paragraph endings. Vary the structure only for a specific reading benefit. Never merge sentences separated in the clarity pass. Refer any conflict back to that pass. Avoid inserting fragments to change a score.
6. **Humanity.** Identify the people affected and the people responsible. Replace abstract subjects with supported people, objects or actions where useful. A system may be represented by an operator, dated state or constraint. Do not ascribe a wish, belief or choice to it.
7. **Color.** Keep telling details and trace reported observations to their sources. Separate the narrator’s imagery from what a witness sensed or thought. Flag missing evidence and refer questions about the effect of an image to pass 8.
8. **Voice.** Check the declared register, supplied guidance and the writer’s own language. Preserve a steady tone or a deliberate shift when it suits the passage. Consider what a literal account would lose in perception, emphasis, rhythm or attitude. Keep a metaphor that serves that purpose. Flag unsupported implications even in an effective image.
9. **Mechanics.** Check grammar, usage and house style after voice. Return any substantive change to the appropriate earlier pass.
10. **Formulaic language.** Apply `slop-detector` for its ten signatures, applicability and statuses. Supply the associated source notes and any caller-provided `hedge-detector` findings. Missing inputs leave S10 or S8 unassessed as applicable. Confirmed absence of source notes makes S10 not applicable. Report partial coverage. Do not claim a complete scan when an input or check is missing. Remove only rhetorical repetitions of uncertainty. Protect all List B words. Repeat mechanics on every changed line.

## Preserve the strength of each claim

| Level | What the wording supports |
|---|---|
| S5 | Dated, sourced fact |
| S4 | Quantified finding with stated conditions |
| S3 | Association or co-occurrence |
| S2 | Inference or suggestion |
| S1 | Possibility or disputed claim |

Record the before and after level for each change. Undo changes in either direction, including exaggeration, unnecessary hedging of a documented fact and lost precision. Record the reason for every reversal. A changed verb can alter meaning even if a sentence still seems to occupy the same level.

| Candidate edit | Decision |
|---|---|
| Replace “was associated with” with “caused.” | Revert. The source establishes an association. |
| Change “Output declined 4% in Q3” to “Output collapsed.” | Revert. The change loses the period and magnitude and adds a judgment. |
| Remove “according to the filing.” | Revert if it changes who asserts the claim. Keep the attribution in the revised passage. |
| Change “The team made a decision to pause” to “The team decided to pause.” | Accept when the record names the team and documents the decision. |

## List A and List B

**List A** contains candidates for deletion when redundant. Check rather, somewhat, generally, virtually, pretty, slightly, a bit, a little, quite, very, really, actually, basically, essentially, in order to, the fact that, it should be noted, it is important to note, and needless to say.

Check the work the word does first. In a claim about how often an event occurs, “generally” limits its scope. Replace it with a count and denominator if documented. Otherwise keep the qualifier and log the missing detail.

**List B** protects words that convey evidence or uncertainty. Retain approximately, estimated, roughly, may, might, appears, suggests, is consistent with, in this sample, in this cohort, under these assumptions, as of [date], reported, alleged, and preliminary. Protect other necessary qualifications as well. Even a stylistic review must leave them intact.

## Diagnostics and delivery

Report the sentence-length series, mean and standard deviation by paragraph and for the piece, with the settings used. The defaults for general readers flag a mean outside 15–20 words, low variation (SD under the smaller of 7 words and 60% of the mean), a lack of sentences under 8 words per 150 words and three consecutive sentences within two words of one another. Explain any unusually long sentence. Keep a passage unchanged if it already reads clearly.

The working range for the brevity pass is a 10–20% reduction. Explain a small or zero cut using candidates reviewed. Above 30%, compare each original proposition with the revision. Never remove evidence or add filler to achieve a target.

Return the edited draft if authorized, the claim ledger with reversals, pass results, clarity split log, issues for other reviewers, missing evidence, rhythm and brevity measurements, settings and partial checks. Withhold the edited draft if any change in claim strength or loss of a required qualifier remains unresolved.

Use the [full-edit rubric](resources/evaluators/rubric_prose_force_and_rhythm.json). Minimum average 3.5.
