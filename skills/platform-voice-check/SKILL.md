---
name: platform-voice-check
description: Audits generated substacker platform rewrites for voice fidelity before Distribution Translator handoff. Checks banned vocabulary, opener, paper attribution, preserved facts and hedges, and platform tone. Returns PASS, FAIL, UNASSESSED, or intentional SKIPPED per artifact, with retry counts and an explicit next owner. Failed drafts remain failed after retries; the writer reviews them. Use for platform voice checks, distribution gates, and slop-leak checks.
---

# Platform Voice Check

## Inputs

Require the caller's requested-platform list, generated artifact paths, source essay/spine, intentional skip reasons, and rewrite-loop count per artifact (initial check = 0). Read the actual `voice-profile.md` and the section overlay when applicable. Resolve output paths under the caller's publication workspace.

Primary platforms are Substack Note, LinkedIn, and cross-post; X is optional. A specific-platform rerun may request a subset. A missing requested artifact is `UNASSESSED`, not an intentional skip. An X file containing only the caller's explicit skip verdict is `SKIPPED`; do not scan that verdict as a thread. Missing required profile/overlay leaves the affected audit `UNASSESSED`, with the exact missing input recorded. Never invent citations or a clean result.

## Workflow

```
Audit the requested platform outputs:
- [ ] Step 1: Resolve requested artifacts, explicit skips, profile/overlay, and retry counts
- [ ] Step 2: For each assessable rewrite:
    - Scan voice-don'ts (banned vocabulary, emoji, exclamations, generic opener, custom CTA)
    - Scan voice-dos (opener classification, hedge/fact preservation, paper attribution)
    - Apply the platform-specific tonal checks
- [ ] Step 3: Emit voice-check.md with per-artifact results, remaining flags, and the next owner
- [ ] Step 4: Return repairable FAIL results to Distribution Translator for rewrite and re-audit
- [ ] Step 5: After permitted retries, return the explicit terminal status below
```

## Platform-specific tonal checks

| Platform | Expected tone shift | Flag if |
|---|---|---|
| Substack Note | Closest to essay voice | Over-polishing changes the writer's voice |
| X | More declarative, more quotable | Tone drifts from the profile; preserve every evidence-bearing hedge |
| LinkedIn | Practitioner, slightly less confessional | Tone changes the source's actor, experience, or certainty |
| Cross-post | Third person | Any first-person use ("I argue…") |

## Output format

Write `ops/distribution/{date}-{slug}/voice-check.md`. Include each requested artifact; unrequested platforms do not receive a result.

```yaml
---
agent: distribution-translator
date: YYYY-MM-DD
post_slug: {slug}
status: PASS | REVISION_NEEDED | NEEDS_USER_REVIEW | BLOCKED | SKIPPED
next_owner: distribution-translator | writer | caller
results:
  substack-note.md:
    result: PASS | FAIL | UNASSESSED | SKIPPED
    rewrite_loops: 0 # 0, 1, or 2 completed rewrite-and-re-audit loops
    reason: {remaining flags, missing inputs, intentional skip reason, or passed checks}
  # Repeat for each requested artifact.
---
```

The body gives each artifact's path, result, completed checks, and outstanding flags with line/location and the governing voice-profile citation. Include source passages for factual or hedge changes. For X, identify the affected variant and tweet. Record missing inputs and intentional skips separately from voice violations. End with the next owner and the exact action needed.

## Retry and handoff rules

Distribution Translator owns rewriting; this skill audits and does not edit platform files. On `FAIL`, return flags to the matching rewrite method, then audit the revised artifact. Count each completed rewrite plus re-audit as one loop; the initial audit does not consume a retry. Allow at most two loops per artifact for this run. Do not reset the counter when another platform passes.

Apply these statuses in order after completing any independent checks and permitted repairs:

| Condition | Status | Next owner and action |
|---|---|---|
| Any requested check is `UNASSESSED` | `BLOCKED` | Caller supplies the named missing input; other artifacts retain their actual results |
| Any `FAIL` has retries remaining | `REVISION_NEEDED` | Distribution Translator rewrites and re-audits the affected artifact |
| `FAIL` remains after its two loops | `NEEDS_USER_REVIEW` | Writer receives the failed draft, outstanding flags, and design note; chooses revision or an explicit exception |
| Every requested item is intentionally skipped | `SKIPPED` | Writer is told no platform rewrite was produced and why |
| All generated rewrites pass, with only intentional skips otherwise | `PASS` | Writer reviews the passing drafts and posts manually if desired |

An exhausted retry returns the best available **draft for review**, not a passing artifact. Keep its per-artifact `FAIL` and attach:

> DESIGN-NOTE: {platform} still fails {named checks} after two rewrite loops. Draft for writer review only; no passing voice clearance.

A writer's exception is recorded separately and never relabeled `PASS`. This skill and Distribution Translator perform no publishing.

## Guardrails

1. Every profile-based voice flag cites the actual profile/overlay line. Missing context is an unassessed check, not an invented violation or pass.
2. Retry exhaustion cannot turn `FAIL` into `PASS`. The writer owns the next decision.
3. Do not edit the platform files directly; return the flag list to the rewrite owner.
4. Check banned-vocabulary patterns first; tonal checks second. Neither can override factual fidelity.
5. Preserve paper attribution and evidence-bearing hedges. A source-backed statement cannot become more certain merely to suit a platform.
6. No emoji in generated rewrites. Intentional skip verdicts are not rewrites to repair.

## Quick reference

- Input: requested outputs, explicit skips, actual profile/overlay, source essay/spine, and retry counts.
- Output: one `voice-check.md` with per-artifact results, overall status, and next owner.
- Failed draft → at most two repairs → passing draft or failed draft handed to the writer; missing inputs stay blocked.
