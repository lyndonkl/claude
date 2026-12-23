# The Claim-Strength Ledger

Before changing a verb or cutting a qualifier, identify what the source establishes. Check the revised sentence against that evidence. An edit can change who made a claim, how certain it is, or how many cases it covers.

## The strength ladder

| Level | Name | Markers | Example |
|---|---|---|---|
| S5 | Asserted fact | dated, sourced, no modal | "Fab 14 shut on 4 March 2021." |
| S4 | Quantified finding, conditions stated | a number plus a scope | "In this cohort, the share of late returns fell 8 points." |
| S3 | Association or co-occurrence | associated with, coincided with, followed, correlates with | "The tariff coincided with a 15% fall in imports." |
| S2 | Inference or suggestion | suggests, is consistent with, indicates, appears | "The ablation suggests the tokenizer caused the regression." |
| S1 | Possibility or dispute | may, might, could, some argue, alleged, preliminary | "Reserves may be understated." |

S-level is a property of the **evidence**, not of the sentence. The sentence's job is to report it. Editing changes sentences; it never changes evidence; therefore editing may never change S-level.

---

## Ledger format

Build it before Pass 2. One row per claim-carrying sentence.

| id | sentence (before) | S | strength markers | source | pass | S after | verdict |
|---|---|---|---|---|---|---|---|
| 12 | The rollout was associated with a 12% drop in checkout errors. | S3 | "was associated with" | dashboard export 2024-05 | Force | S3 | PRESERVED |
| 19 | The assay suggests the compound binds ACE2. | S2 | "suggests" | Fig 3, internal report | Force | S5 | **VIOLATION, reverted** |
| 27 | In this sample, churn rose roughly 4 points. | S4 | "in this sample", "roughly" | cohort file | Brevity | S5 | **VIOLATION, reverted** |

The ledger diff goes in the run report. Reverts are reported, not hidden. In every risk class, an unresolved claim-strength or load-bearing qualifier violation blocks delivery of the edited draft. Risk labels do not relax factual fidelity.

---

## Verb-swap danger table

The left column is what a force pass reaches for. The right column is what it costs.

| From | To | Delta | Allowed? |
|---|---|---|---|
| was associated with | drove, caused, produced | S3 to S5 | No |
| coincided with | triggered, set off | S3 to S5 | No |
| suggests, indicates | shows, proves, demonstrates, confirms | S2 to S5 | No |
| may, might | will, does | S1 to S5 | No |
| contributed to | caused | S3 to S5 | No |
| correlates with | predicts | S3 to S4 causal | No |
| declined 4% | collapsed, cratered, plunged | magnitude inflation inside S4 | No |
| rose 3 points | surged, exploded | magnitude inflation | No |
| one model estimates | the data show | S2 to S5 | No |
| reported that X | X | attribution deleted | No |
| was silenced (actor unknown) | an engineer silenced | actor invented | No |
| was reduced by the team | the team reduced | passive to active, actor named in material | **Yes** |
| there was a decline of 12% in errors | errors fell 12% | expletive killed, strength held | **Yes** |
| conducted an analysis of the logs | analyzed the logs | nominalization killed | **Yes** |
| after adoption, there was a decline in median time from 19 days to 11 | after adoption, median time fell from 19 days to 11 | sequence and figures preserved | **Yes** |

---

## Silent strength moves

Strength changes without any verb changing. Treat each of these deletions as a strength edit requiring a ledger check.

1. **Attribution dropped.** "According to the 2019 filing, reserves fell" to "Reserves fell."
2. **Scope dropped.** "In this cohort", "in this sample", "among firms with revenue over $50m", "in the 2018-2022 window."
3. **Date dropped.** "As of Q2 2023" removed from a claim about a moving quantity.
4. **Estimate marker dropped.** "approximately", "roughly", "estimated" removed from a number that was modeled, not measured.
5. **Units or basis dropped.** "12% year over year" to "12%."
6. **Plural evidence collapsed to a singular claim.** "Three of the five studies found" to "Studies found."
7. **Hedge moved from clause to nothing during a slop-audit hedge-stack reduction.**
8. **A range narrowed to its midpoint.** "$1.0bn to $1.4bn" to "about $1.2bn."

---

## Anti-overcorrection

Preserve certainty when the source establishes a fact.

- Bad: "The plant appears to have possibly closed in March" when the filing confirms the plant closed in March.
- Good: "The plant closed in March."
- Bad: "Sources suggest she may have resigned on 12 June" when the letter explicitly confirms that the resignation took effect on 12 June.
- Good: "She resigned on 12 June."

A date on a letter alone establishes when it was dated. Verify the effective date separately.

---

## Why List A and List B are different lists

Check what each word contributes in context. A narrator’s “a little” may express deliberate understatement. In a measurement it can limit the size of a change. Preserve both uses if removing the words would change the reader’s understanding.

**List A: review for redundancy**
rather, somewhat, generally, virtually, pretty, slightly, a bit, a little, quite, very, really, actually, basically, essentially, in order to, the fact that, it should be noted, it is important to note, needless to say

**List B: protected, never auto-cut**
approximately, estimated, roughly, may, might, appears, suggests, is consistent with, in this sample, in this cohort, under these assumptions, as of [date], reported, alleged, preliminary

**The scope exception in detail.** Some List A words do real work in analytical prose by naming a base rate or a coverage fraction. Three moves are available, in order of preference:

1. Replace with the scope from the material. "Retail sales generally recover within two quarters" to "In seven of the nine postwar recessions, retail sales recovered within two quarters."
2. If the material does not supply the scope, keep the word and log a reporting gap.
3. Never simply delete, which converts a base-rate claim into a universal law.

The same applies to "typically", "in most cases", "tends to", and "on average" when they are the only thing standing between the sentence and a false universal.

---

## Worked ledger examples

These examples use hypothetical source material.

**Clinical study.** “It was found in the trial that the intervention was associated with a reduction in 30-day readmissions of approximately 18%.” The revision keeps the association (S3) and the estimate.

> In the trial, the intervention was associated with about an 18% reduction in 30-day readmissions.

“The intervention cut readmissions 18%” would assert causation, drop the time window and make the figure sound exact.

**Supply chain.** The source reports a decline in on-time deliveries from 91% to 74% among tier-two suppliers since a port closed.

> On-time delivery from tier-two suppliers fell from 91% to 74% after the port closed.

“After” preserves the timing. Blaming the port closure for the decline would require separate evidence.

**Market history.** Suppose three historians quoted in the source credit Morgan’s intervention with stopping the panic of 1907. Keep the attribution.

> The three historians credit Morgan’s intervention with stopping the panic of 1907.

Omitting the historians would turn their interpretation into an assertion by the narrator.

**Software.** A writer describes a scheduler as wanting to keep the queue short. Check the configured rule and the log. Suppose the rule triggers eviction when queue depth exceeds 400 and the log records the four longest-running jobs being evicted on 14 April.

> The scheduler evicts jobs once queue depth exceeds 400. On 14 April it evicted the four longest-running jobs.

Without the rule and log, flag the missing evidence. A metaphor about the scheduler’s intentions cannot supply a threshold or a date.
