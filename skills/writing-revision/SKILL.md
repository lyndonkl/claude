---
name: writing-revision
description: Reviews an existing draft for excess wording, difficult sentences and rhythm. Use for editing, tightening or improving flow. Protects sources, qualifications and the writer’s voice.
---

# Writing Revision (Three-Pass System)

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
3. Keep words that specify who acted, what changed, how it was measured and what remains uncertain.
4. **First reading is correct reading**: Readers shouldn't need to re-read sentences (Pinker)
5. **Rhythm creates engagement**: Varied sentence lengths and strong endings keep readers moving

## Workflow

Copy this checklist and track your progress:

```
Three-Pass Revision:
- [ ] Pass 1: Cut clutter (analyze -> improve)
- [ ] Pass 2: Reduce cognitive load (analyze -> improve)
- [ ] Pass 3: Improve rhythm (analyze -> improve)
```

**Before starting:** Review [resources/revision-guide.md](resources/revision-guide.md) for the complete three-pass system with examples and the full transformation demonstration.

Analyze the requested draft or excerpt before each pass. Keep chat-only analysis in the response. For authorized file work, save the named analysis files in the agreed directory and consult them before editing. The filenames below apply only to file-based work. For diagnosis alone, report the observation and proposed change for each pass. Skip editing and report any unperformed checks. Follow this scope throughout.

### Pass 1: Cut Clutter (Zinsser/King)

**Goal.** Remove words that repeat an idea or obscure the action.

Step 1.1 - Analysis: Read the requested draft or excerpt. Record findings in `writer-pass1-clutter-analysis.md` identifying all instances of: adverbs (-ly words), qualifiers (very, really, quite, somewhat), passive voice, weak verbs (is, are, was, were, has/have/had), throat-clearing phrases, and cliches. Calculate word count and set target for 10-25% reduction.

Step 1.2 - Improvement: Review the findings before editing. Replace ornamental comparisons with the direct meaning, remove unnecessary modifiers and name the actor where the record permits it. The usual targets of cutting 10–25% of words and 70% of adverbs are secondary to accuracy and voice. Preserve qualifications such as “approximately” and “reportedly”. Compare the result with the original and explain any missed target.

See [resources/revision-guide.md - Pass 1](resources/revision-guide.md#pass-1-cut-clutter-zinsserking) for detailed examples.

### Pass 2: Reduce Cognitive Load (Pinker)

**Goal.** Help first-time readers understand each sentence on the first reading.

Step 2.1 - Analysis: Read the requested draft or excerpt. Record findings in `writer-pass2-cognitive-load-analysis.md` identifying all issues: garden-path sentences (temporarily mislead readers), buried topics, subject-verb-object separated by more than 7 words, ambiguous pronouns, broken topic chains, sentences requiring re-reading.

Step 2.2 - Improvement: Use the analysis to revise only the agreed text: fix garden-path sentences, signal topic at start of each sentence, keep subject-verb-object close, clarify pronouns, repair topic chains, break overly complex sentences. Check the transitions aloud if possible. Otherwise report a silent review and leave the read-aloud check unassessed.

See [resources/revision-guide.md - Pass 2](resources/revision-guide.md#pass-2-reduce-cognitive-load-pinker) for detailed examples.

### Pass 3: Improve Rhythm (Clark)

**Goal:** Create engaging flow through sentence variety and strong endings.

Step 3.1 - Analysis: Record sentence lengths by paragraph, runs of five or more similar lengths and sentence endings in `writer-pass3-rhythm-analysis.md`. Note where the writer introduces new information and where a specific detail might help explain a general claim.

Step 3.2 - Improvement: Use the analysis to check emphasis, clarity and rhythm. Read aloud if possible and report what was tested. For a shift in scope, use `ladder-of-abstraction`. Identify the place and period a pattern covers, the source that supports it and the detail that helps the reader understand it. Do not change the factual meaning to vary sentence length.

See [resources/revision-guide.md - Pass 3](resources/revision-guide.md#pass-3-improve-rhythm-clark) for detailed examples.

Validate using [resources/evaluators/rubric_revision.json](resources/evaluators/rubric_revision.json). **Minimum standard**: Average score >= 3.5.

## Pass Overview

| Pass | Focus | Method | Target |
|------|-------|--------|--------|
| Pass 1 | Clutter | Zinsser/King | Cut 10-25% word count |
| Pass 2 | Cognitive Load | Pinker | No re-reading needed |
| Pass 3 | Rhythm | Clark | Varied lengths, strong endings |

## Guardrails

**Requirements:**

1. **Preserve meaning**: Keep the author's intended meaning intact while cutting or restructuring
2. **Analyze before improving**: Record findings first and keep them in the requested medium.
3. **Complete coverage**: Cover the entire agreed draft or excerpt in each pass.
4. **Measure reduction**: Track actual word count reduction in Pass 1 (target 10-25%)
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
- Revised draft with tracked word count reduction
- Summary of changes made in each pass
