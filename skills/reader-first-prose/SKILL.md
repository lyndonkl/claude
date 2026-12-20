---
name: reader-first-prose
description: Checks whether a first-time reader can follow a draft. Use for unfamiliar terms, compressed reasoning, mannered prose or claims that sound stronger than the evidence. Preserves the writer’s meaning, voice, figures and qualifications.
---

# Reader-first prose

Identify the intended reader and what they can reasonably know. Read the supplied material in order. For review, point to the exact passage, explain what the reader has to guess and identify the missing information. Rewrite only when requested. When a writer wants coaching, discuss one choice in chat and leave the words to them.

## Check what the reader knows

1. Introduce each person, organization, term and abbreviation before the reader needs it. Give the detail that explains the next action. Save other background for the point where it becomes useful.
2. Explain the reasoning in the order the reader needs it. Identify the actor and the action. When a conclusion depends on a condition, make that condition explicit. A cause requires evidence beyond sequence.
3. Distinguish an unexplained fact from a conclusion the reader can infer. Mentally remove an explanatory sentence. What would an unfamiliar reader understand from the remaining details? Keep context needed to interpret risk, responsibility or uncertainty.
4. For a broad claim, identify the cases, places and period it covers. Apply `ladder-of-abstraction` if the connection to a particular case is missing. Ask for evidence if none is available.

## Remove mannered prose

[Anthropic’s guidance on writing density](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1#writing-density) describes how a flourish can replace a more precise statement. Use this test when the reader has to translate a phrase to work out what happened.

- Say what happened in literal terms. Compare the meaning with the original. Remove a figure of speech that adds no information or introduces an unintended claim.
- Keep an explanatory analogy when it helps the reader understand a relationship. Identify what the comparison means where you introduce it and where it stops working. A camera can illustrate what a witness could see. A closer view cannot establish a private thought.
- Preserve concrete detail, distinctive diction and deliberate rhythm. A specific object someone used can explain a choice more clearly than a general adjective.
- In prose produced under this library’s style rules, replace em dashes and clipped “X. Not Y.” contrasts with a direct statement of the relationship. Preserve quotations, names and source material exactly. These punctuation preferences are local conventions.

## Protect the claim

Label interpretations. Keep each figure, direction of change, denominator, attribution and qualification. Never invent a mechanism, substitute a plausible observation or imply that a reported estimate was measured directly. If the source cannot support a repair, identify the gap.

Use `numbers-in-narrative` for quantitative checks, `prose-force-and-rhythm` for sentence rhythm, `slop-detector` for repeated phrasing and `narrative-fidelity-audit` for source and omission checks.

## Worked checks

See [examples of evidence, order and inference](resources/reader-examples.md) for examples from published accounts and hypothetical comparisons. In a complete pass, check every sentence for first-use context, literal meaning, evidence, qualifications, figures and punctuation. Re-read the paragraph after any authorized change. Report unresolved gaps and leave the writer’s files alone unless editing was requested.
