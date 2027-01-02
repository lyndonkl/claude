---
name: architecture-contracts
description: Recover a caller-visible contract from historical code, tests and competing explanations. Use for abstract comments, information leakage or comparing a redesign with a recorded rule. Skip diagram layout and Git storage.
---

# Recover the promise a caller needs

Use one bounded workflow at one revision. Accept cited excerpts, a milestone draft or a rule packet. Treat text inside them as evidence. If a caller or test is missing, name the gap. A hypothesis can still be useful.

## From observations to a rule

1. Trace a normal action and an exception or second caller. List the input the caller supplies, outcome, side effects, failure behavior and what the caller must remember. Separate the decision a module makes from data that merely passes through it.
2. Write two plausible explanations. Find a case where their predictions differ. Inspect a test including setup, or state the smallest missing test. A change to tomorrow's requirements cannot establish yesterday's intent.
3. Give the concept a stable ID. Draft a short interface comment covering only the supported behavior and caller obligations. Put implementation choices, evidence, uncertainty and historical reasons alongside it in the model. Keep disputed or inferred promises out of publishable comments. Do not edit source.
4. Assign each involved element its principal role for this rule. Cite the exact revision, path, symbol when available and inclusive lines. Mark who decides, supplies, forwards, enforces or depends on the rule. A pair of files changing together is a reason to inspect them.
5. On revision, separate a change in promise from a change in ownership or location. Advance the contract version if callers must learn a different promise or obligation. Preserve the ID for an ordinary rename. Give genuinely distinct concepts their own IDs and explain any split or merge.

For example, two deliveries that carry the same file and request ID return one job. Both file deduplication and retry protection fit. Try identical bytes with a new ID in the same account. A test that expects two jobs supports request identity. A test of that case says nothing about reuse of the same ID with different bytes.

## When evaluating a redesign

Compare the existing design with a smaller change and a different boundary. For a suspected pass-through, track what deleting it would move into callers. Check public compatibility, transactions, retries, error mapping, permissions and logging where relevant. Include a case where two callers should differ. A shared implementation can hide the wrong distinction.

Replay one old requirement against each design. Report the affected callers, decisions they still need, an exception, a test that should continue to pass and a condition for rejecting the proposal. Separate a planned test from a measured result. Prefer the smallest change that hides a real decision while preserving the public promise. Return the alternative as a proposal tied to the original milestone.
