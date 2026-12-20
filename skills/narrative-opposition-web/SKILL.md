---
name: narrative-opposition-web
description: Maps competing interests in researched nonfiction using John Truby’s four-corner opposition model. Use to test a proposed antagonist, distinguish rivals from constraints and check whether the draft supports each party’s role.
---

# Narrative Opposition Web

## Table of Contents
- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [Opponent Warrant Tiers](#opponent-warrant-tiers)
- [When the Protagonist Is a System](#when-the-protagonist-is-a-system)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

Use `narrative-arc-mapping` for the full arc, `systemic-protagonist` to check agency and accountability, and `writing-structure-planner` to sequence the material. For a single position use `dialectical-mapping-steelmanning`. For challenges to a thesis use `deliberation-debate-red-teaming`. For causal analysis use `causal-inference-root-cause`.

**Attribution.** In each result, credit John Truby’s *The Anatomy of Story* for the four-corner model, shared goal and opponent’s justification. Identify numeric tests and limits as local defaults. “Satellite” is a local label for a party that only opposes the protagonist.

## Core Principles

Each corner represents a defensible response to the same problem. Define that problem first. To identify an opponent, look for two parties competing for the same scarce resource, opportunity or decision. Losing a contest tells us little about a participant’s motives.

When a deadline, physical limit or other constraint explains the difficulty, name it and show when it affected the outcome. A story can have a complication without a personal antagonist. Record the absence of an opponent when that is what the evidence shows.

## Workflow

Copy this checklist and track your progress:

```
Opposition Web Progress:
- [ ] Step 1: State the central moral problem as one question
- [ ] Step 2: Warrant every candidate before it becomes a corner
- [ ] Step 3: Complete the worksheet and compare each pair of positions
- [ ] Step 4: Run the best-possible-opponent audit on corner B
- [ ] Step 5: Run the delete test, the exposure check, and the drive collapse check
```

**Step 1: State the central moral problem as one question**

Step 1.1. Ask a question that allows distinct, defensible answers. For a remote delivery service, try “How much additional cost is justified to reach the last few households?” A question about one party’s negligence asks for a verdict and can obscure the competing priorities.

Step 1.2. Compare the documented positions. If all parties agree, report that no opposition is established and stop.

Step 1.3. For value-neutral material, such as a benchmark result or a pricing mechanism, record that there is no moral problem to assess and complete only the constraint inventory in [the evidence guide](resources/opponent-warrant.md).

**Step 2: Warrant every candidate before it becomes a corner**

Step 2.1: List every candidate opponent. For each, gather three independent evidence types: COMPETITION (both sought the same scarce object at overlapping times), AWARENESS (each knew of the other), DIRECTED ACTION (at least one act by A the record shows was taken *because of* B).

Step 2.2: Tier each candidate per [Opponent Warrant Tiers](#opponent-warrant-tiers). Three of three is an opponent, two is a rival, one or zero is environmental pressure. Record the tier and the citation for each evidence type.

Step 2.3. Use verbs appropriate to the evidence tier even in working notes. Check that the sources support the specific action each verb implies.

Step 2.4: If no candidate reaches two of three, do not proceed to a web. Go to the mystery substitute in [resources/opponent-warrant.md](resources/opponent-warrant.md).

**Step 3. Complete the worksheet and compare positions**

Step 3.1. Place the protagonist at A and the best-supported opponent at B. Keep a rival labeled RIVAL if no candidate meets all three tests. For C and D, look for parties that affect the protagonist’s weakness in different ways. A difference of opinion alone is insufficient.

Step 3.2. Complete the [four-corner worksheet](resources/four-corner-worksheet.md) for each supported party. List three to five things each party values. Cite an action or statement for each. Mark inferred values as inferences or remove them.

Step 3.3. PUSH CHECK. Identify the sharpest difference between each pair. If their value labels overlap, use the record to make the distinction more precise or reduce the number of corners. Preserve genuine shared values in the notes.

Step 3.4. CONFLICT CHECK. Cite what each pair contests. For a party that conflicts only with A, look for a documented dispute with another party. If there is none, classify it as a satellite and reduce the web accordingly.

**Step 4: Run the best-possible-opponent audit on corner B**

Step 4.1. Apply the [seven checks](resources/opponent-warrant.md) to B in order. Test the shared goal, necessity, persistence, value conflict, common traits (the double), power parity and justification. For a constraint, use the system variants of checks 5–7. Never assign it a personality.

Step 4.2. For a documented party, include a first-person justification paragraph in the worksheet. Label it as an analytical reconstruction, never as a quotation or story text. Base it on the party’s statements, conduct and information available then. Avoid invented motives, self-accusations or evasions. Would a competent holder of this view recognize the argument? If you lack evidence for a defensible answer, report the gap.

Step 4.3. FALSIFICATION PASS. If B makes a stronger case than A, swap their roles and repeat the analysis. Keep B’s strongest supported argument intact.

**Step 5: Run the delete test, the exposure check, and the drive collapse check**

Step 5.1. DELETE TEST. Remove C and D one at a time. Record which argument changes. If a party has no effect, show its distinct contribution with evidence or drop it from the web. Explain why the web has fewer corners.

Step 5.2. EXPOSURE CHECK. Flag each named living person or active institution. List the party, role, tier, adverse inference, support for each evidence type and what remains unproven. Interview consent alone does not establish consent to this framing. Leave that decision to a human.

Step 5.3. COLLAPSE CHECK. Without a finished draft, mark this check pending. With a draft, count appearances by C and D between the plan and resolution (the drive section). The local target for each is three appearances, including one in the last third of that section. For a party below target, explain whether to expand its documented role, reduce it or remove it. See [the audit procedure](resources/four-corner-worksheet.md).

Validate using [resources/evaluators/rubric_narrative_opposition_web.json](resources/evaluators/rubric_narrative_opposition_web.json). **Minimum standard:** average score >= 3.5.

## Opponent Warrant Tiers

Use the strongest description the evidence supports. A permitted verb still requires evidence of that particular action.

| Evidence present | Tier | Permitted verbs | Forbidden |
|---|---|---|---|
| Competition + awareness + directed action (3/3) | **OPPONENT** | targeted, countered, retaliated against, undercut, moved to block | — |
| Any two of three | **RIVAL** | competed with, gained share against, bid against, arrived at the same time | any verb implying the act was aimed at the other party |
| One or none | **ENVIRONMENT / CONSTRAINT** | coincided with, constrained, bound, was present during, set the ceiling on | every transitive verb of intent |

**Illustrative municipal transit case**

A city funds a parallel road in the year streetcar ridership declines. That timing alone supports saying that the events coincided. To claim the city aimed to reduce ridership, look for evidence of competition, mutual awareness and a decision directed at the streetcar service. A claim that the road caused the decline requires its own causal evidence.

When two tests pass, document the rivalry and identify the missing evidence.

## When the Protagonist Is a System

1. Check whether a physical limit, capital cost, regulation or deadline actually constrained the outcome. Specify when and how. For example, a falling market price and a series of closures are observable. Claims that participants intended consolidation need separate sources.
2. Use a human or institution’s documented defense of the constraint for the values and justification in B. If no such representative exists, put the constraint in the inventory. A constraint alone cannot satisfy the opponent requirement in a full Truby arc.
3. Check who had the information and authority to act differently. Name those actors and describe the limits they faced. Consult `systemic-protagonist` for the full accountability check. Avoid assigning personality types to institutions.
4. If the account suggests nobody could change the system, look for a documented partial success or the conditions under which change occurred before. Record uncertainty if neither is known.

## Guardrails

- Preserve the evidence tier throughout the analysis. Never promote a rival to an opponent to satisfy a structural requirement.
- Report when the evidence supports fewer parties or no moral problem. A generic label such as “the public” requires evidence for a specific position before it can represent a corner.
- Keep the justification as a working analysis. A reconstruction cannot establish an actual statement, private thought or motive.
- If both opponents change their understanding, test for a distinct third position that neither held initially. Require evidence of both changes.
- Keep real decision-makers visible. Replacing unsupported intent with passive phrasing can obscure who actually took an action.
- Flag adverse inferences for a human decision. Distinguish the planned web from its later assessment in a finished draft.

## Quick Reference

**Key resources:**
- **[resources/four-corner-worksheet.md](resources/four-corner-worksheet.md)**: the full worksheet fields, push and conflict and delete tests, the drive collapse audit procedure, three worked webs (open-source governance, public-health logistics, a scientific replication controversy)
- **[resources/opponent-warrant.md](resources/opponent-warrant.md)**: warrant evidence test, verb tier table with worked repairs, the seven-gate best-possible-opponent audit, justification paragraph templates with strawman-versus-steelman contrasts, the mystery substitute, the system constraint inventory, the exposure escalation format
- **[resources/evaluators/rubric_narrative_opposition_web.json](resources/evaluators/rubric_narrative_opposition_web.json)**: quality scoring

**Inputs required:**
- The research corpus, with sources that can be cited per claim
- The chosen protagonist and the particular weakness each party or constraint affects
- Whether the protagonist is a person or a system
- The draft, if the collapse check is being run

**Outputs produced:**
- The central moral problem as one question, or a recorded finding that none exists
- A warrant table: candidate, evidence type present, citation, tier, permitted verbs
- Worksheet for supported corners, with push, conflict and delete test results
- For a supported B, a labeled first-person justification that passes the recognition test
- A constraint inventory when the protagonist is a system
- An exposure list of named living parties in adversarial slots, escalated for human decision
- A report of appearances per corner in the drive section, or a pending check until a finished draft exists
