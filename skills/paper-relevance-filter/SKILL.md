---
name: paper-relevance-filter
description: Scores a candidate paper against a keyword watchlist and a relevance-criteria document, returning KEEP/DROP/REVIEW with a one-line rationale and a 0-100 relevance score. Combines keyword-match strength, criteria-fit, and a historical-context check (was this paper or its preprint already covered in a recent digest). Domain-neutral - usable for any literature-scan workflow. Use after fetching candidate papers from bioRxiv, medRxiv, or PubMed and before clustering or synthesis. Trigger keywords - paper relevance, filter papers, keep or drop, score papers, relevance rationale.
---

# paper-relevance-filter

Decide whether a fetched paper belongs in this week's digest. Output is a per-paper decision (KEEP / DROP / REVIEW), a 0-100 score, and a one-line rationale that the user can audit.

## Workflow

```
- [ ] Step 1: Load relevance criteria + the watchlist + last-4-weeks kept-paper IDs
- [ ] Step 2: Score each paper on three axes (match, criteria, novelty)
- [ ] Step 3: Combine to a 0-100 score; map to KEEP / REVIEW / DROP via thresholds
- [ ] Step 4: Apply tie-breakers (cap output at requested max kept count)
- [ ] Step 5: Return decisions + a calibration summary
```

**Step 1 — Inputs**

The caller hands the skill:
- `papers`: normalized paper records, such as the search result's `records` array; never pass a whole source/search envelope as a paper
- `extractions` (optional): available extraction text keyed by paper ID, supplied by the caller after extraction; use it as evidence for criteria fit and preserve its stated limitations
- `watchlist`: list of keywords/phrases (with optional weights — default weight 1.0)
- `criteria`: text from `relevance-criteria.md` describing what fits and what doesn't
- `prior_ids`: set of `id` values that appeared as KEEP in any of the last 4 digests (used for exact-identity checks)
- `prior_records`: prior kept records with `id`, `title`, digest date/ID, and any known version/publication links with evidence. The caller owns this history and cross-source identity resolution. An explicitly empty history is valid for a first run; missing history is not evidence of novelty. If prior IDs exist but their required title/version metadata is unavailable, report the gap and REVIEW affected identity-uncertain papers rather than inventing matches.
- `max_kept`: target ceiling, e.g. 25 (the digest will not exceed this)

**Step 2 — Three-axis scoring**

For each paper, compute three sub-scores in [0, 1]:

**Axis 1 — Match strength (0-1)**
- 0.0 if no watchlist keyword appears in title or abstract
- 0.5 if a keyword appears once in the abstract only
- 0.7 if a keyword appears in the abstract more than once OR in title once
- 1.0 if a keyword appears in the title AND abstract, or multiple distinct keywords match

If keywords carry weights (some matter more than others), require finite nonnegative weights and multiply by the maximum matched weight, capping the resulting axis score at 1.0. Missing weights default to 1.0.

**Axis 2 — Criteria fit (0-1)**
This is the qualitative axis. Read the abstract against the relevance-criteria document. The criteria typically state:
- In-scope concepts (the field/method the user actually wants)
- Out-of-scope concepts (look-alikes the keyword filter might let through)
- Required minimums (e.g., "must report empirical results", "must be primary research, not commentary")

Score:
- 1.0 — clearly in-scope, meets minimums, no look-alike traps triggered
- 0.7 — in-scope but borderline (review article on the topic; short report; preprint with no methods detail in abstract)
- 0.4 — partially in-scope (touches the topic but the paper's main subject is elsewhere)
- 0.0 — out-of-scope or trips an explicit exclusion (e.g., "exclude pure-theory papers" and the abstract is pure theory)

If the criteria document is silent on a paper's territory, default to 0.7 and flag for REVIEW.

A null abstract is valid. Match keywords against the title and any available abstract; use supplied extraction evidence for criteria fit. If the available evidence cannot establish a required criterion, return REVIEW with an evidence-gap rationale (unless the already-covered override forces DROP). Do not invent an abstract or treat an unknown method/result as established.

**Axis 3 — Novelty (0-1)**
- 0.0 for the same already-covered record/version (exact ID/version or caller-established duplicate identity); force DROP.
- 0.5 for a distinct journal publication or materially revised version linked by the caller to a covered preprint/version; cite the established link and prior digest. A shared DOI prefix such as `10.1101/` never establishes identity.
- 1.0 when the supplied history establishes no prior coverage or version match.

Use normalized titles (lowercase, strip punctuation, collapse whitespace) and Levenshtein ratio >0.9 to **flag a possible identity match**, not prove a duplicate or journal/preprint relationship. Unresolved identity/history gaps force REVIEW (unless a definite exclusion or already-covered override forces DROP); report novelty as unassessed and the combined score as unavailable instead of fabricating it. The caller resolves cross-source identity and returns the evidence for a rerun.

**Step 3 — Combine and threshold**

```
score = 100 * (0.45 * match + 0.45 * criteria + 0.10 * novelty)
```

Match and criteria carry equal weight (a paper that mentions your keywords once but is wildly out-of-topic should not score higher than one that's deeply on-topic with a single mention). Novelty is a small finger on the scale — enough to demote already-covered work but not enough to drop a genuinely important journal-version-of-preprint update.

Decision thresholds (default; the calling agent may override):

| Score    | Decision | Notes                                                          |
| -------- | -------- | -------------------------------------------------------------- |
| `70 ≤ score ≤ 100` | KEEP     | Goes into the digest                                           |
| `50 ≤ score < 70` | REVIEW   | Boundary cases — caller decides whether to escalate to user    |
| `0 ≤ score < 50` | DROP     | Filtered out, reason logged in the dropped-papers section      |

Override order: an explicit criteria exclusion or definite already-covered identity forces DROP regardless of score; uncertain required evidence, silent criteria or unresolved identity forces REVIEW. Apply numeric thresholds only after those guards. A known score may still accompany a REVIEW, but an unassessed axis makes `score: null`. The papers section may list already-covered items for traceability.

**Step 4 — Tie-breakers when KEEP > max_kept**

When more papers score ≥ 70 than `max_kept`:

1. Preserve the evidence-based scores and overrides; a space constraint does not change criteria fit.
2. Sort eligible KEEPs by score descending, using canonical ID as a stable tie-breaker; keep at most the nonnegative integer `max_kept` and demote the rest to REVIEW. Surface the capacity reason in the calibration summary. Never promote a guarded REVIEW to fill an empty slot.

Never demote to DROP what scored ≥ 70 unless explicitly forced.

**Step 5 — Return**

```json
{
  "decisions": [
    {
      "id": "10.1101/2026.05.07.123456",
      "decision": "KEEP",
      "score": 95.5,
      "axes": {"match": 0.9, "criteria": 1.0, "novelty": 1.0},
      "rationale": "Title + abstract match, with supplied keyword weight 0.9; in-scope (primary methods paper, empirical); novel in supplied history.",
      "tags": []
    },
    {
      "id": "PMID:39000000",
      "decision": "KEEP",
      "score": 81.5,
      "axes": {"match": 1.0, "criteria": 0.7, "novelty": 0.5},
      "rationale": "Strong keyword match; review article (criteria penalty); journal version of preprint covered 2026-15.",
      "tags": ["journal-version-of:2026-15"]
    },
    {
      "id": "PMID:39111111",
      "decision": "DROP",
      "score": 32.5,
      "axes": {"match": 0.5, "criteria": 0.0, "novelty": 1.0},
      "rationale": "'protein language model' appears once in abstract but the paper is a clinical trial enrollment report — out of scope.",
      "tags": ["look-alike-trap"]
    }
  ],
  "calibration": {
    "kept": 2,
    "review": 0,
    "dropped": 1,
    "force_dropped_already_covered": 0,
    "demoted_for_cap": 0,
    "stricter_pass_applied": false
  }
}
```

## Common Patterns

**Pattern A — Strict weekly digest**: defaults above. Tight thresholds; max_kept=25.

**Pattern B — Catch-up over multiple weeks**: run per-week with `prior_ids` and `prior_records` growing together each iteration. Don't pool all 3 weeks of papers and filter once — you'll lose the historical-context signal.

**Pattern C — Topic deep-dive (user wants more, not less)**: relax max_kept to a high number (e.g. 100), keep thresholds, return the full ranked list. Only do this on explicit user request.

**Pattern D — Sanity-check the watchlist itself**: run with explicitly empty `prior_ids = []` and `prior_records = []` and look at calibration.dropped. If the same theme keeps getting dropped for criteria reasons, the watchlist may be drifting away from intent.

## Guardrails

1. **Never decide based on title alone if the abstract is available.** Titles overstate; abstracts qualify.
2. **Missing abstracts do not establish or erase relevance.** Use supplied extraction evidence with its provenance/limitations; KEEP only when it establishes every required criterion and the other gates pass. Otherwise REVIEW the evidence gap. Preserve `abstract: null` and upstream warnings; never manufacture abstract text.
3. **Always explain the DROP.** A one-line rationale per dropped paper is non-negotiable — without it the user cannot audit the filter or notice systematic blind spots.
4. **Don't conflate "out of scope" with "low quality".** This skill judges fit, not quality. A high-quality paper outside scope is a DROP; a low-quality paper inside scope is a KEEP with a rationale flag.
5. **Don't auto-update the watchlist.** If you notice the criteria are pulling in a class of papers the watchlist doesn't anticipate, surface it in the calibration summary; the user owns the watchlist edit.
6. **Don't dedupe inside this skill.** The caller is responsible for cross-source dedupe (a bioRxiv preprint and its PubMed publication are *the same paper* and must be merged before this skill sees them, otherwise novelty scoring breaks).
7. **Don't use unbounded LLM judgment for axis 2.** Keep the criteria-fit decision anchored to the explicit `relevance-criteria.md` text. If something's not in the criteria, the answer is REVIEW with rationale "criteria silent" — not "I think it fits."

## Quick Reference

| Decision | Score | Action by caller                                     |
| -------- | ----- | ---------------------------------------------------- |
| KEEP     | 70+   | Include in digest, cluster, synthesize                |
| REVIEW   | 50 to <70, or a guarded evidence/identity gap | Surface in a "boundary cases" section, ask user       |
| DROP     | 0 to <50, or a definite exclusion/duplicate | Log in dropped-papers list with rationale             |

| Axis     | Default weight | What it measures                                    |
| -------- | -------------- | --------------------------------------------------- |
| Match    | 0.45           | How strongly watchlist keywords appear in title/abs |
| Criteria | 0.45           | Qualitative fit against `relevance-criteria.md`     |
| Novelty  | 0.10           | Not already in last-4-weeks digests                 |
