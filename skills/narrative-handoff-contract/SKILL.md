---
name: narrative-handoff-contract
description: Creates or checks architecture.json for a formal nonfiction handoff. Use before drafting from an approved plan, when revising the structure or when reporting a defect to the planner. Conversational advice requires no contract or validation.
---

# Narrative Handoff Contract

## Core Principles

Apply this method only to production work. For a question about a story decision, stay in conversation. Do not create files, run the validator or certify a plan. A separate request for a production handoff requires every check below.

- `architecture.json` is authoritative. Generate its Markdown companion from the JSON. Keep `contract_version` and `spine_version` so the recipient knows which revision to use.
- Build claim IDs with `narrative-evidence-ledger`. Trace each supported slot and scene through the ledger to material outside the workflow’s output directory.
- Record missing evidence and the decision for each gap. A fully supported plan may have no gaps. Never add or hide one to change a validation result.
- Only the architect may revise the plan. The writer controls the authorized scope. Return defects using [the escalation object](#the-escalation-object). Use `narrative-fidelity-audit` for a separate review of completed prose.

## Workflow

### 1. Prepare the plan or inspect the supplied version

When creating a handoff, follow [the schema and worked example](resources/schema.md). Save the JSON incrementally as each slot is settled. When checking an existing plan, inspect the supplied version and report defects to its owner. Do not silently change a plan received for drafting.

Record the model, source collection, timestamp and claim IDs actually consulted in `run_header`. Identify skipped claims when coverage is partial. Include the frame, form, protagonist, designing principle, selected structure, alternatives, slots, gaps and excluded claims. For the formal story arc, use the results of `narrative-arc-mapping`. The table below distinguishes its working labels from contract values.

### 2. Validate every production handoff

Run the installed [validator](resources/validate_architecture.py) before releasing the plan and again when receiving it for drafting. Repeat after any correction. Resolve `SKILL_DIR` to the installed folder containing this `SKILL.md`. Ask the caller for a missing path. Use the consumer project’s absolute paths for the plan, original evidence and output directory.

```sh
python3 "$SKILL_DIR/resources/validate_architecture.py" "/absolute/output/architecture.json" \
    --corpus-root "/absolute/corpus" --output-root "/absolute/output"
```

- Record the command, exit status and diagnostics. Exit 0 means the implemented checks passed. Review warnings. Exit 1 indicates a contract violation. Exit 2 indicates missing or unreadable input or invalid JSON. Use `--strict` in CI to reject warnings. Leave it off while drafting.
- Withhold the handoff if validation cannot run or returns a nonzero status. The planner must correct errors and rerun the checks.
- Inspect the sources separately. The script can flag paths into the output directory, but it cannot establish that a claim ID points to a real source or that the source supports the claim. Resolve IDs through the ledger. Missing or circular support blocks handoff.

### 3. Specify what the recipient may do

Only `narrative-architect` creates or updates `demand-manifest.md`. Include absolute paths, the authorized beat IDs, explicit exclusions, style requirements and expected outputs. Read it back without relying on earlier conversation. Resolve any ambiguity before handing off.

The receiving `scenewright` reads the manifest without modifying it. Check it against the caller’s explicit request and validated plan. If it is missing, inconsistent or unclear, stop and return the issue to the caller. Never create a replacement, expand the scope or treat receipt as permission to draft or delegate.

### 4. Receive and route escalations

Record defects in `escalations_received`. An `architecture` defect needs a change to the plan. A `reporting` gap requires evidence. If the structure changes, increment `spine_version`, invalidate the prior draft and repeat the scene plan and all later checks. Revalidate before another handoff.

## Slot, scene and gap checks

| Field | What to check |
|---|---|
| `slots[].status` | Use `FILLED` for supported steps marked PRESENT in planning, `INFERRED` for a disclosed inference and `ABSENT` for a missing step. Keep NOT APPLICABLE and its reason in the working assessment. It is not a contract status. |
| `slots[].evidence[]` | Require claim IDs for every FILLED or INFERRED slot. Record why they support it and the causal tier. Only L1 supports causal wording. |
| `slots[].empty_slot_move` | Each ABSENT slot requires DECLARE, DOWNGRADE or REDESIGN. |
| `gaps[].disposition` | Assign exactly one of RESEARCH, REDESIGN, DECLARE or CUT per gap. Never draft unsupported details for later review. |
| `scenes[].tagged_line` | One label per scene, at most 200 characters. Keep construction fields brief and free of story prose. |
| `scenes[].provenance[]` | Trace each scene to its claims and check that its `slot_id` exists. |
| `scenes[].representativeness` | The planner compares each example to the source collection. Mark the opener, climax and closer as `median`, `tail` or `unique` as appropriate. |
| `dead_column[]` | Retain excluded findings. Distinguish `did_not_support` from `CONTRADICTED`. The reader must see contrary evidence. |

An example of the difference between the two decisions is a missing witness account. The planner can mark the slot ABSENT with `empty_slot_move: DECLARE` and assign `disposition: RESEARCH` to the reporting gap if the writer intends to seek the account. Record both decisions. Do not infer what the witness saw.

## The escalation object

```json
{
  "beat_id": "b14",
  "layer": "reporting",
  "defect": "The plan calls for a scene, but no dated record identifies what happened at the meeting.",
  "what_would_resolve_it": "Obtain the meeting minutes or an attributed account from a participant."
}
```

For an `architecture` example, a plan may present the meeting as the cause of a decision that was recorded earlier. Request a revised sequence and a supported account of the decision.

## Guardrails

- Allow at most one INFERRED slot, never at the climax or thesis. Require disclosure within two sentences of the claim in the main text.
- Inspect every filled slot, even when all are populated. Do not treat a successful validator run as source verification.
- Use only the authorized output directory and beat IDs. Distinguish the planner’s proposed work from the writer’s permission to draft.

## Quick Reference

**Inputs.** A claim set or evidence ledger with stable IDs, chosen structure and slots, corpus and output roots, and the relevant scope or contract version.

**Outputs.** The architect returns the validated plan and demand manifest or the blocking issue with diagnostics. A recipient reports validation results and any escalation naming the affected beat, layer, defect and resolution. Consult the [quality rubric](resources/evaluators/rubric_narrative_handoff_contract.json) for review.
