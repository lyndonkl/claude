---
name: ingest-inbox-item
description: Ingests a single file from the substacker inbox/ into corpus/seeds/ as a normalized markdown seed with full frontmatter. Orchestrates format normalization, topic tagging, intuition-density scoring, dedupe, changelog, ledger update, and inbox-file move to .processed/. Use when the user drops raw material into inbox/ and runs /ingest, at session start, or whenever a single inbox file needs to become an indexed seed. Trigger keywords — ingest, inbox, new note, new transcript, new highlight, index this, add to corpus.
---

# Ingest Inbox Item

## Table of Contents

- [Workflow](#workflow)
- [Frontmatter schema](#frontmatter-schema)
- [Worked example](#worked-example)
- [Guardrails](#guardrails)
- [Related skills](#related-skills)

**Related skills:** Uses `normalize-format`, `tag-by-topic`, `score-intuition-density`, `dedupe-against-corpus`, `update-topic-ledger`. Called by the Librarian agent for each file in `inbox/`.

## Workflow

Copy this checklist and track progress per file:

```
Ingest one inbox file:
- [ ] Step 0: Compute source_fingerprint from the original file bytes; inspect .librarian-state.json for a verified completed source or an incomplete run to reconcile
- [ ] Step 1: Invoke normalize-format → body + partial frontmatter
- [ ] Step 2: Invoke tag-by-topic → topics + pending_tags
- [ ] Step 3: Invoke score-intuition-density → score + signals
- [ ] Step 4: For each normalized output, compute its body fingerprint and invoke dedupe-against-corpus → CREATE | LINK | SKIPPED
- [ ] Step 5: Resolve all output IDs and archive destination without overwriting any existing path; record the source/chunk mapping in an in-progress state entry
- [ ] Step 6: Write and read back each new seed; status=seed, manual_edits=false
- [ ] Step 7: For LINK, apply only permitted backlinks after the new seed exists; append/reconcile changelog entries and topic-ledger updates exactly once per output
- [ ] Step 8: Verify every output, index/changelog change and source/chunk state mapping; record ready-to-archive
- [ ] Step 9: Move the intact source to a non-conflicting .processed/ destination, then verify destination fingerprint and source absence
- [ ] Step 10: Mark the source completed only after the verified move; report actual paths and any incomplete work
```

**Step 0**: Source identity is SHA-256 over the original file bytes. Seed identity
is separately SHA-256 over each exact normalized UTF-8 body, excluding generated
frontmatter. Never compare a whole export's hash with a normalized chunk hash.
Use actual hash computation, not invented digests. Preserve existing state fields;
legacy entries without a declared hash scope are hints to reconcile against actual
files, not proof that every chunk was ingested. A completed source maps to all of
its output seed IDs (or verified exact duplicates), not only the first chunk.

**Step 1**: `normalize-format` handles all supported formats (plain markdown, `.jsonl` Claude Code sessions, `.json` Claude.ai exports, Readwise exports, transcripts with speaker labels, link captures). Returns one or more `{body, partial_frontmatter}` pairs — multi-chunk outputs possible for long transcripts.

**Step 2**: `tag-by-topic` proposes 1–4 tags from the controlled vocabulary. If none match, it logs to `topic-ledger.md#pending-tags` and still assigns the closest existing tag.

**Step 3**: `score-intuition-density` computes 0–10 from 8 explicit signals. Auditable.

**Step 4**: `SKIPPED` applies to one normalized output, not the whole multi-chunk
source. Continue the other chunks and retain each duplicate's verified target.
`LINK` creates a distinct new seed with related IDs; it never merges bodies.

**Step 6**: Use `corpus/seeds/{id}.md`, with the source date when known (otherwise
the recorded ingestion date), a title slug, and a chunk suffix where needed.
Resolve collisions by finding the next unused `-vN` suffix, not by assuming `-v2`
is free. Resume a recorded output only after its body/provenance match the pending
entry; never overwrite a manually edited seed or an unrelated collision.

**Step 7**: Changelog format: `YYYY-MM-DDThh:mm | ADDED | {seed-id} | from {original_path} | density={N} | topics={comma-list}`

### Recovery and archive boundary

These filesystem operations are not a transaction. Before resuming an incomplete
source, read the recorded output IDs and actual seeds, backlinks, changelog and
ledger. Reuse verified completed chunks; repair only missing authorized changes.
Reconcile topic counts from actual corpus membership instead of incrementing them
again, and do not append duplicate ADDED entries. If state and files cannot be
reconciled, stop that source and report the conflict rather than choosing a side.

Any failed write or verification leaves the source in the inbox when it is still
there and returns `incomplete` with the successful artifacts and remaining steps.
Do not delete partial outputs as rollback. If the move succeeded but the final
state write failed, locate and verify the recorded archive before retrying; never
reingest it or claim the source remained in the inbox. Existing archive names
require an unused suffix; never overwrite another archived source.

## Frontmatter schema

`source.fingerprint` identifies this normalized seed body for corpus deduplication;
`source.source_fingerprint` identifies the original file bytes for ingestion and
archive recovery. Every chunk from one source shares the latter but has its own
body fingerprint and ID.

```yaml
---
id: 2026-04-23-dropout-as-ensemble-thinned-networks
title: "Dropout as ensemble over thinned networks"
created: 2026-04-21T09:14:00-07:00
source:
  type: inbox-note
  original_path: inbox/2026-04-21-dropout-as-ensemble.md
  ingested_at: 2026-04-23T14:32:01-07:00
  fingerprint: sha256:7c1d...
  source_fingerprint: sha256:9b2e...
topics: [regularization, ensembling, dropout]
intuition_density:
  score: 8
  signals: [analogy_present, concrete_worked_example, counterfactual_offered, reframe_against_default, biology_to_ai]
status: seed
provenance:
  author: kushal
  confidence: owned
links:
  related_seeds: [2026-03-11-l2-as-gaussian-prior]
  parent_source: null
section_affinity: [agent-workshop]
word_count: 87
manual_edits: false
---

[body: preserved verbatim from normalize-format output]
```

## Worked example

**Input**: `inbox/2026-04-21-dropout-as-ensemble.md` (87 words, plain markdown, user's own note).

**Run**:
- Step 0: fingerprint new → proceed.
- Step 1: normalize-format → body unchanged (plain markdown); title from first line or filename.
- Step 2: tag-by-topic → `[regularization, ensembling, dropout]`; `dropout` new → logged to pending-tags.
- Step 3: score → 8; signals fired: analogy_present, concrete_worked_example, counterfactual_offered, reframe_against_default, biology_to_ai.
- Step 4: dedupe → near-match `2026-03-11-l2-as-gaussian-prior` at Jaccard 0.32 (below 0.5 threshold) → CREATE (not LINK).
- Step 6: Write `corpus/seeds/2026-04-21-dropout-as-ensemble-thinned-networks.md` with full frontmatter.
- Step 7: Changelog: `2026-04-23T14:32 | ADDED | 2026-04-21-dropout-as-ensemble-thinned-networks | from inbox/2026-04-21-dropout-as-ensemble.md | density=8 | topics=regularization,ensembling,dropout`
- Step 8: Ledger: `regularization` seeds 3→4, temperature→hot; `ensembling` 1→2; `dropout` new row added.
- Step 9: After output/index/state verification, move the intact source to the resolved unused archive path and verify its source fingerprint.
- Step 10: Mark the source completed with its archive path and all verified seed IDs.

**Output**: one seed file, one changelog line, three ledger updates, one moved file.

## Guardrails

1. If normalization fails or returns `needs-input`, leave the original in the inbox and report the reason. If a later stage fails, report partial work and recover as described above; never claim an atomic ingest.
2. If topic-tagger proposes a tag not in the controlled vocabulary that cannot map to one, log to pending-tags — never silently invent.
3. Find an unused seed/archive suffix for every collision; never overwrite.
4. Never ingest files under `inbox/.processed/` or `inbox/.trash/`.
5. Run single-threaded. Parallel ingests corrupt the ledger and changelog.
6. Archive a source containing exact duplicates only after all its chunks have a verified destination and state record. An all-duplicate source can use `-duplicate-of-{matched-seed-id}` when unambiguous, with collision checks; do not rewrite matched seeds.

## Quick reference

- **Idempotent**: yes (fingerprint check in step 0).
- **Writes**: one seed file + one changelog line + ledger updates + one moved inbox file + state update.
- **Failure mode**: format error halts the pipeline for that one file; other files continue.
