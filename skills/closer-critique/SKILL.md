---
name: closer-critique
description: Checks how a Substack post ends and verifies any required series scoreboard. Use for a requested closing critique or the structural pass of an editorial review. Skip scoreboard checks for non-series drafts.
---

# Closer Critique

## Table of Contents

- [Closing archetypes](#closing-archetypes)
- [Scoreboard check (series posts)](#scoreboard-check-series-posts)
- [Workflow](#workflow)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)

The Editor uses this method during the structural pass. Return findings for the closing only. The Editor combines them with the rest of the review.

## Closing archetypes

| Archetype | Example | Verdict |
|---|---|---|
| **Bolded maxim** | **"Test the decisions your readers actually face."** | PASS |
| **Forward-looking question / statement** | "Game 6 is tomorrow. The scoreboard will move." | PASS |
| **Compressed mechanism** | "Losing the instructions at the handoff forces the next team to start over." | PASS |
| **Gratitude beat** | "I'm grateful for it." (after a reader-correction post) | PASS |
| **Series scoreboard** | Running tally with the required one-paragraph financial disclaimer | Check the records below before passing |
| **"In summary…" or "To conclude…"** | prompt residue | **FLAG tier-2** |
| **Custom CTA** | "If this resonated, subscribe!" | **FLAG tier-1** |
| **No close / dangling** | Post ends mid-thought | **FLAG tier-1** |

## Scoreboard check (series posts)

Use the draft’s front matter to identify its series. A series post requires the scoreboard specified by `style-guide.md` and the series rules. Check the whole closing section, including the block above any final maxim.

```
Running tally: P&L $NNN.NN, Brier 0.NN, W-L N-N
This week: +$N.NN or -$N.NN on {bet}.
```

| What the draft shows | Return to the Editor |
|---|---|
| No series | Mark the scoreboard check inapplicable. Assess the prose. |
| Required scoreboard absent | Record a tier-1 structural blocker. The absence itself establishes the defect. There are no displayed values to verify. This requires `no-go` when the rest of the review is complete. |
| Scoreboard shown, evidence unavailable | Record the unverified values and the missing records. The review is `blocked` until verification is possible. |
| Scoreboard shown, records contradict a value or a required field is absent | Flag the specific tier-1 defect and cite the evidence or applicable rule. Check any other displayed values. |
| Complete scoreboard with verified figures | Pass the scoreboard check only. Separately assess any closing prose. |

An unrelated incomplete required check still makes the overall review `blocked`. Retain any known defects. Never clear the whole draft from the closing check alone.

## Workflow

1. Read the front matter, applicable rules and closing section. Classify the last paragraph and any separate maxim.
2. For a series, apply the table above. Only for displayed values, check the reporting window and source records. Compare additive totals with the prior tally where applicable. Verify any Brier score separately.
3. Return the closing classification, specific flags, supporting evidence and outstanding checks. Identify the missing inputs for any unverified figure. Leave the draft untouched.

## Worked example

In this invented example, a Kalshi Log draft ends with a maxim and omits the required scoreboard. Report a tier-1 structural blocker. If all other checks are complete, the Editor returns `no-go`.

In a second version, the writer adds a tally. The prior record shows P&L of $127 and a 4–3 record. The new result adds one win and $7.50. That supports $134.50 and a 5–3 record. A reported Brier score of 0.19 still needs its own evidence and evaluation window. Until those arrive, the Editor returns `blocked`. When the records verify the score, the scoreboard check can pass.

For a non-series essay ending “After two weeks of training, the model held. I do not know whether it would hold on a different dataset,” the last sentence states a real limit. Assess that closing on its merits and skip the scoreboard.

## Guardrails

1. Apply the scoreboard table before recommending any verdict for a series close.
2. Scoreboard format follows `style-guide.md` exactly. Deviations (missing W-L, missing Brier) are tier-1.
3. Custom CTA ("subscribe if this resonated!") = tier-1. Substack's platform boilerplate is fine.
4. Dangling close ("... and that's what I think about attention") = tier-1.
5. Don't flag bolded maxims that are a full paragraph of prose — bolded-for-emphasis within a paragraph is different from a one-sentence maxim close. Accept both forms.
6. A series can end with the scoreboard and disclaimer alone. The maxim is optional.
7. Never invent a tally, trade result, prediction or score. Leave missing values open and request the records that would establish them.

## Quick reference

- Input: last paragraph + draft frontmatter, applicable style-guide/series rules, and current/prior source records when scoreboard verification is required.
- Output: classification + verdict + scoreboard-check result for series posts.
- Record each blocker once. The Editor applies the overall verdict rules.
