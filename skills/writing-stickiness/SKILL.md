---
name: writing-stickiness
description: Uses the Heath brothers’ SUCCESs framework to assess what readers may remember. Use for a pitch, essay or presentation when a writer wants to evaluate the main idea, examples, credibility or emotional impact.
---

# Writing Stickiness Enhancement

## Table of Contents

- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [SUCCESs Framework Overview](#success-framework-overview)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

**Related skills:** Use `writing-structure-planner` for planning structure, `writing-revision` for prose revision, `writing-pre-publish-checklist` for final quality checks.

## Core Principles

1. **Six dimensions of stickiness**: Simple, Unexpected, Concrete, Credible, Emotional, Stories
2. Score the existing message and explain where readers may lose the main idea.
3. Prioritize the criteria that fit the purpose and audience.
4. Use a documented particular to help readers picture a process. Compare it with a larger pattern only when the evidence supports the comparison.
5. One person’s experience can show the cost of a decision. Data about a defined group can show how common that experience was. Check each claim independently.

## Workflow

For a Storycraft question, discuss what an unfamiliar reader might infer, remember or still wonder. Use `story-discovery` for coaching. Stop after the relevant advice without scoring, drafting, editing or creating files. For a full assessment, use the process below. Keep chat-only analysis in the conversation, and revise only when requested. Treat scores as editorial judgments. Do not claim measured reader reactions without reader feedback.

Copy this checklist and track your progress:

```
Stickiness Enhancement:
- [ ] Step 1: Analyze against SUCCESs framework
- [ ] Step 2: Improve weak principles
- [ ] Step 3: Score and refine
```

**Before starting:** Review [resources/success-model.md](resources/success-model.md) for the complete SUCCESs framework with all 6 principles, stickiness scorecard, and before/after examples.

Analyze the entire document first and output findings to an analysis file in the current directory, then read that file to make improvements. This ensures complete coverage.

**Step 1: Analyze against SUCCESs framework**

Step 1.1: Read entire draft. For file-based work, save the review as `writer-stickiness-analysis.md`. Assess the draft against all 6 SUCCESs principles:

- **Simple** (0-3): Identify core message in 12 words or fewer. List competing messages. Rate clarity and focus.
- **Unexpected** (0-3): Identify surprise elements or curiosity gaps. Note where expectations could be violated. Rate attention-getting power.
- **Concrete** (0-3): List visualizable details. Identify abstract sections needing examples. Rate sensory specificity.
- **Credible** (0-3): Identify credibility sources (statistics, testability, authority, vivid details). Note unsupported claims. Rate believability.
- **Emotional** (0-3): Identify emotional connections and personal benefits. Note where motivation could be strengthened. Rate "care factor."
- **Stories** (0-3): Identify story or human elements. Note opportunities to add narrative. Rate mental simulation potential.

Step 1.2: Calculate total current stickiness score out of 18. Present findings to user.

See each principle's section in [resources/success-model.md](resources/success-model.md) for detailed scoring guidance.

**Step 2: Improve weak principles**

Step 2.1: Read the analysis. Select up to three relevant principles scoring 0 or 1. If none need work, explain the result and stop.

Step 2.2: On a review-only request, report the recommended changes and stop before revision. If editing is authorized, address the relevant issues below.
- **Simple**: Summarize the main idea in twelve words or fewer. Preserve qualifications needed to make it true.
- **Unexpected**: Identify an expectation the evidence challenges. Avoid suspense that depends on hiding a material fact.
- **Concrete**: Identify a sourced action readers can picture. Retain the context needed to interpret it.
- **Credible**: Cite a reliable record or show how the reader can test the claim. A vivid detail alone cannot establish a fact.
- **Emotional**: Explain the stakes for someone affected. Do not assign feelings without evidence.
- **Stories**: Check what someone tried, what complicated their efforts and what happened. Preserve an unresolved outcome.

Step 2.3: Present improved version to user with changes highlighted.

See [resources/success-model.md](resources/success-model.md) for specific techniques and examples for each principle.

**Step 3: Score and refine**

Step 3.1: Score the revised message using the [Stickiness Scorecard](resources/success-model.md#stickiness-scorecard).

Step 3.2: For a score below 12, reassess up to two relevant weak criteria once. Keep only changes supported by the evidence and consistent with the writer’s intent.

Step 3.3: Present final scored version with before/after comparison.

See [resources/success-model.md - Complete Example](resources/success-model.md#complete-example) for transformation patterns.

Validate using [resources/evaluators/rubric_stickiness.json](resources/evaluators/rubric_stickiness.json). **Minimum standard**: Average score >= 3.5.

## SUCCESs Framework Overview

| Principle | Key Question | Technique |
|-----------|-------------|-----------|
| **S**imple | What's the ONE core idea? | Commander's intent in 12 words |
| **U**nexpected | What will surprise readers? | Schema violation + curiosity gaps |
| **C**oncrete | Can readers visualize it? | Sensory details, specific examples |
| **C**redible | Why should readers believe it? | Human-scale stats, testability |
| **E**motional | Why should readers care? | Individual focus, identity appeal |
| **S**tories | Can readers simulate the experience? | Challenge/connection/creativity plots |

**Scoring:** Each principle rated 0-3. Total out of 18. Target 12+ for good, 15+ for excellent.

## Guardrails

**Requirements:**

1. **Score before improving**: Always analyze and score the current state before making changes
2. **Target weakest first**: Focus improvements on the lowest-scoring principles
3. **Preserve accuracy**: Never sacrifice truthfulness for stickiness - credibility matters
4. **Context-appropriate**: Not every piece needs maximum stickiness - match to purpose
5. **Re-score after improving**: Always score the revised version to measure improvement

**Common pitfalls:**
- Improving already-strong principles while ignoring weak ones
- Adding surprise that's random rather than relevant to the core message
- Using statistics that are too large to grasp (billions, trillions)
- Treating a single person as representative without a comparison
- Telling instead of showing when adding stories

## Quick Reference

**Key resources:**
- **[resources/success-model.md](resources/success-model.md)**: Complete SUCCESs framework, all 6 principles, scorecard, examples
- **[resources/evaluators/rubric_stickiness.json](resources/evaluators/rubric_stickiness.json)**: Quality scoring criteria

**Inputs required:**
- Draft text or message to enhance
- Target audience (if known)
- Context (presentation, article, email, pitch, etc.)

**Outputs produced:**
- Stickiness analysis with per-principle scores
- Improved version targeting weak principles
- Before/after comparison with score improvement
