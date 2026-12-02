---
name: wc-signal-emitter
description: Validates and persists FIFA World Cup Fantasy signal files to signals/YYYY-MM-DD-{type}.md. Checks the required frontmatter (type, round, date, emitted_by, confidence, source_urls), range-checks declared numeric signals, confirms every factual claim carries a source URL or "manager-provided", rejects unknown signal types, and refuses to persist a signal that fails validation (returning errors to the caller). Keeps the inter-agent signal layer auditable so downstream agents can trust what they read and never re-derive it. Use whenever an agent or skill writes a signal.
---

# wc-signal-emitter — validate + persist signals

Implements the persistence side of `footballfantasy/context/frameworks/signal-framework.md`. Agents communicate through structured signal files; this skill is the gate that keeps those files trustworthy, so downstream agents can read rather than recompute.

Before validation, require the caller's resolved workspace root, signal framework, round/date, and authorized output path. Read the supplied framework; a bundled example does not create or amend that external schema. A delegated worker writes only its assigned artifact. Missing or incompatible schema returns `needs_schema` with the inline payload and exact missing contract, without a signal write.

## Workflow
```
- [ ] 1. Receive the signal (frontmatter + body) and its declared type
- [ ] 2. Validate frontmatter, type, numeric ranges, source citations
- [ ] 3. If valid → write to the authorized, schema-compatible output path, read it back, and return the path
- [ ] 4. If invalid → do NOT persist; return the validation errors so the caller can fix and retry
```

## Validation checklist
- **Frontmatter present:** `type`, `round`, `date`, `emitted_by`, `confidence` (0–1), `source_urls`.
- **Type known:** this family produces `scout`, `player-ev`, `clean-sheet`, `fixture`, `ownership`, `candidate`, `fitness`, `offspring`, `verify`, `synthesis`, `captain-ladder`, `matchday-timing`, `chip-plan`, `transfer-plan`, and `board`. Confirm the exact type and payload are declared by the supplied `signal-framework.md`; a missing declaration returns `needs_schema`, never an invented alias or silent framework edit. Reject types outside the supported contract.
- **Numeric ranges and units:** require finite numeric values. Probabilities and confidence are in [0,1]; `own_pct` is percent in [0,100]; `captaincy_share` is a fraction of owners in [0,1]. For the supported doubling-captain model, `EO` / `effective_ownership` is percent in [0,200], and `EO_fraction = EO / 100` is in [0,2]. Verify the supplied rules support that model before applying it. `xEV` and expected point contributions may be negative when scoring includes penalties; they are finite signed points, not probabilities. Variance is nonnegative; unknown values remain unknown and may persist as null only if the supplied schema allows them. Out-of-range, ambiguous-unit, or nonfinite values are rejected, never clamped here.
- **Citations:** every factual input traces to an actual consulted URL, a dated manager-provided input, or an upstream artifact recorded in `inputs` whose evidence supports that input. Artifact paths are provenance, not URLs. Validate that trace before accepting a derived score; never invent a URL. Estimated values must be labeled with their basis and confidence ≤0.35 for unconfirmed load-bearing inputs. A lower confidence does not supply a missing required input or authorize an unsupported computation.
- **Confidence sanity:** confidence matches the framework bands (unconfirmed load-bearing fact ⇒ ≤0.35).

## On failure
Do **not** write the file. Return the specific errors. Append a repeated-failure note to `tracker/calibration-review.md` only when the caller explicitly authorizes that shared write; delegated single-output workers return the errors to their coordinator instead. The caller fixes and retries.

## Naming
Use the caller's exact resolved path when it matches the supplied framework, including round-scoped paths such as `signals/<round_id>/synthesis-<scope>.md`. Otherwise the framework may use `signals/YYYY-MM-DD-<type>[-<scope>].md`. Round id remains required in frontmatter. Do not silently choose another path or overwrite an existing artifact: require explicit overwrite authorization and confirmation the prior writer finished. Keep the path inside the selected workspace's authorized signal directory.

## Guardrails
- **No silent persistence of unvalidated signals.** A bad signal poisons every downstream reader; reject it.
- **Preserve evidence status.** Estimates stay estimates; unresolved required facts block their dependent result. A citation or confidence cap is not proof that a calculation ran.
- **One signal, one file.** Don't append unrelated signals into one file; downstream readers glob by type+round.
