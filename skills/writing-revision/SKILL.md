---
name: writing-revision
description: Reviews an existing draft for excess wording, difficult sentences and rhythm. Use for editing, tightening or improving flow. Protects sources, qualifications and the writer’s voice.
---

# Writing Revision (Three-Pass System)

For a craft question about one phrase, explain its effect in chat and stop. Leave the wording to the writer. Use the three passes for a requested review or edit of a draft or excerpt.

## Table of Contents

- [Core Principles](#core-principles)
- [Workflow](#workflow)
- [Pass Overview](#pass-overview)
- [Guardrails](#guardrails)
- [Quick Reference](#quick-reference)

**Related skills:** Use `writing-structure-planner` for planning structure, `writing-stickiness` for memorable messaging, `writing-pre-publish-checklist` for final publishing checks.

## Core Principles

1. **One focus per pass**: Each pass targets one dimension rather than fixing everything at once
2. Compare the word count before and after the first pass. The 10–25% target is a working guide for wordy drafts.
3. Keep words that specify who acted, what changed, how it was measured and what remains uncertain. Preserve quotations and their attribution.
4. **First reading is correct reading**: Readers shouldn't need to re-read sentences (Pinker)
5. Preserve a steady rhythm, deliberate repetition or a change of pace when it suits the writer’s purpose.

## Workflow

Copy this checklist and track your progress:

```
Three-Pass Revision:
- [ ] Pass 1: Cut clutter (analyze -> improve)
- [ ] Pass 2: Reduce cognitive load (analyze -> improve)
- [ ] Pass 3: Improve rhythm (analyze -> improve)
```

**Before starting:** Review [resources/revision-guide.md](resources/revision-guide.md) for the complete three-pass system with examples and the full transformation demonstration.

Analyze the requested draft or excerpt before each pass. Keep analysis in chat unless the writer explicitly requests analysis files. Permission to edit the draft covers only the requested text. If analysis files are requested, use the filenames below in the agreed directory and consult them before editing. For diagnosis alone, report the observation and proposed change for each pass. Skip editing and report any unperformed checks. Follow this scope throughout.

### Pass 1: Cut Clutter (Zinsser/King)

**Goal.** Remove words that repeat an idea or obscure the action.

Step 1.1 - Analysis: Read the requested draft or excerpt. In `writer-pass1-clutter-analysis.md`, identify adverbs, qualifiers, passive voice, weak verbs, introductory filler and clichés. Record the word count. For a comparison, check what a literal account would lose. A metaphor can reveal the narrator’s judgment, evoke a feeling or help readers picture an unfamiliar scale. Flag any implied cause or intention that the sources cannot support.

Step 1.2 - Improvement: Review the findings before editing. Keep an image whose effect would otherwise disappear. Simplify a comparison that only obscures the meaning. Remove unnecessary modifiers and name the actor where the record permits it. Preserve qualifications such as “approximately” and “reportedly”. Treat the usual cuts of 10–25% of words and 70% of adverbs as optional guides for wordy drafts. Record actual changes and explain any decision to keep the passage intact.

See [resources/revision-guide.md - Pass 1](resources/revision-guide.md#pass-1-cut-clutter-zinsserking) for detailed examples.

### Pass 2: Reduce Cognitive Load (Pinker)

**Goal.** Help first-time readers understand each sentence on the first reading.

Step 2.1 - Analysis: Read the requested draft or excerpt. Record findings in `writer-pass2-cognitive-load-analysis.md` identifying all issues: garden-path sentences (temporarily mislead readers), buried topics, subject-verb-object separated by more than 7 words, ambiguous pronouns, broken topic chains, sentences requiring re-reading.

Step 2.2 - Improvement: Use the analysis to revise only the agreed text: fix garden-path sentences, signal topic at start of each sentence, keep subject-verb-object close, clarify pronouns, repair topic chains, break overly complex sentences. Check the transitions aloud if possible. Otherwise report a silent review and leave the read-aloud check unassessed.

See [resources/revision-guide.md - Pass 2](resources/revision-guide.md#pass-2-reduce-cognitive-load-pinker) for detailed examples.

### Pass 3: Improve Rhythm (Clark)

**Goal.** Check whether pacing and emphasis serve the passage. Repetition can be deliberate.

Step 3.1 - Analysis: Record sentence lengths by paragraph, runs of five or more similar lengths and sentence endings in `writer-pass3-rhythm-analysis.md`. Note where the writer introduces new information and where a specific detail might help explain a general claim.

Step 3.2 - Improvement: Use the analysis to check emphasis, clarity and rhythm. Read aloud if possible and report what was tested. For a shift in scope, use `ladder-of-abstraction`. Identify the place and period a pattern covers, the source that supports it and the detail that helps the reader understand it. Do not change the factual meaning to vary sentence length.

See [resources/revision-guide.md - Pass 3](resources/revision-guide.md#pass-3-improve-rhythm-clark) for detailed examples.

Evaluate completed revisions using [the revision rubric](resources/evaluators/rubric_revision.json). The minimum average is 3.5. Follow the rubric’s requirements for individual scores. For diagnosis alone, report findings without scoring a revision that never took place.

## Pass Overview

| Pass | Focus | Method | Target |
|------|-------|--------|--------|
| Pass 1 | Clutter | Zinsser/King | Remove redundancy while preserving voice |
| Pass 2 | Cognitive Load | Pinker | No re-reading needed |
| Pass 3 | Rhythm | Clark | Pacing and emphasis that suit the passage |

## Guardrails

**Requirements:**

1. **Preserve meaning**: Keep the author's intended meaning intact while cutting or restructuring
2. **Analyze before improving**: Record findings first and keep them in the requested medium.
3. **Complete coverage**: Cover the entire agreed draft or excerpt in each pass.
4. **Measure reduction**: Report the word count change for an authorized edit, including zero.
5. **Read aloud**: After passes 2 and 3, report any actual read-aloud test separately from a silent review. Mark unavailable tests unassessed.

**Common pitfalls:**
- Trying to fix everything in one pass (stick to one focus per pass)
- Reviewing only the opening when the writer requested feedback on the entire piece
- Cutting so aggressively that voice is lost
- Not tracking actual word count reduction
- Skipping the analysis phase and jumping straight to editing

## Quick Reference

**Key resources:**
- **[resources/revision-guide.md](resources/revision-guide.md)**: Complete three-pass system with before/after examples
- **[resources/evaluators/rubric_revision.json](resources/evaluators/rubric_revision.json)**: Quality scoring criteria

**Inputs required:**
- Draft text to revise (any stage)
- User's intent or core message (if known)
- Any constraints (word count target, tone preferences)

**Outputs produced:**
- Findings for each pass in the agreed medium (clutter, cognitive load, rhythm)
- Only for authorized edits, the revised text, word count change and summary of changes in each pass
