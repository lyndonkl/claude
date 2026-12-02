---
name: derive-section-voice-overlay
description: Derives a draft per-section voice overlay (deltas against substacker global voice-profile) once a section reaches ≥3 published posts with shared voice tells. Stages a proposal in the Curator review artifact; only installs shared-context/voices/{slug}.md after explicit writer approval. Overlay expresses only the DELTA from global voice — not a full rewrite. Use when a section crosses the 3-post threshold. Trigger keywords — voice overlay, section voice, overlay delta, per-section voice.
---

# Derive Section Voice Overlay

## Workflow

```
When a section reaches ≥3 posts:
- [ ] Step 1: Read all posts in corpus/published/{section}/
- [ ] Step 2: Read global shared-context/voice-profile.md
- [ ] Step 3: Extract patterns present in this section's posts but different from global:
    - Tone shifts (confessional vs technical; register)
    - Structural shifts (scoreboard required; code fences allowed; H2 permitted)
    - Vocabulary shifts (term-of-art allowed; jargon defined on first use)
    - Register permissions (epistolary, second-person, etc.)
- [ ] Step 4: Draft the overlay as a delta (bullet list per category; NOT a full voice profile)
- [ ] Step 5: Embed the complete candidate overlay in the caller-resolved ops/curator review artifact, marked "proposed — awaiting writer approval"; leave the active voices/{slug}.md unchanged
- [ ] Step 6: Return the review path and requested decision to the writer/caller. A derivation request or a commit is not approval of the proposed rules
- [ ] Step 7 (only after explicit approval): verify approval identifies this exact proposal and that the global profile has not changed; then install the approved overlay at shared-context/voices/{slug}.md, read it back, and record the active path and approval in the review artifact
```

If approval is missing or ambiguous, stop after the proposal. If the proposal or global profile changes, obtain a new decision on the updated delta. A contradiction with a global prohibition must be resolved by the writer in the global profile (including any explicit section exception) before the overlay can activate that rule. Do not modify the global profile as part of this skill.

## Overlay schema

```yaml
---
name: voice-overlay-{slug}
section: {slug}
type: voice-overlay
purpose: Voice deltas for {section name} against global voice-profile.
based_on: voice-profile.md (global)
maintained_by: curator (seed) + writer (refinements)
last_updated: YYYY-MM-DD
---

# {Section name} — Voice Overlay

Apply these approved deltas on top of the current global voice-profile for posts in section `{slug}`. Deltas refine compatible defaults; an overlay alone never overrides a global prohibition.

## Tone shifts
- {delta bullet}

## Structural shifts
- {delta bullet}

## Vocabulary shifts
- {delta bullet}

## Register permissions
- {delta bullet}

## Carryovers (emphasized for this section)
- {global rule that matters even more here}

## Things this section does NOT do (anti-overlay)
- {negative rule — what the section explicitly does not do that the global voice might allow}

## Changelog
- YYYY-MM-DD — Initial overlay derived from N posts.
```

## Worked example

**Section**: Kalshi Log (6 posts).

**Detected patterns vs global**:
- Every post has scoreboard at close (absent from global voice).
- Register leans confessional-operational; the "what actually happened" body, not speculative essay.
- Epistolary second-person register appears in 1 of 6 posts — color, not default.
- No post ends on a universal maxim; all close with forward-looking "next match" or "let's find out."

**Overlay draft**:
```yaml
## Tone shifts
- Register leans confessional-operational, not speculative-essay.
- Closer points forward, not upward (universal maxim rare).

## Structural shifts
- Scoreboard block required at the close of every post.
- More numbers per paragraph than global voice allows.
- Short-form is default (≤1500 words).

## Register permissions
- Epistolary second-person register permitted (as in *The Letter*). Color, not default.

## Anti-overlay
- No generalizing to other sports / markets without explicit scope.
- No "lessons for life" closes.
```

## Guardrails

1. Overlay is a delta, not a full voice rewrite. Keep short.
2. Requires ≥3 published posts in the section. Below that, section uses global voice.
3. Stage proposals in the review artifact, outside the active voices directory. Install only after explicit writer approval of the exact proposal is recorded; never infer approval from a commit or missing response.
4. Flag candidate rules that contradict global prohibitions; the writer must resolve the global rule or section exception there before activation. Preserve the active overlay while that decision is pending.
5. Voice overlays are refined over time — first draft is a starting point, not a finished system.
