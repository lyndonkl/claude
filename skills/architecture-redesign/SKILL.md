---
name: architecture-redesign
description: Compare ways to simplify an existing software boundary by replaying a requirement against a cited contract. Use for leaking decisions, duplicate policy or pass-through layers. Skip historical reconstruction, ADR writing and implementation.
---

# Compare a smaller interface with the current design

Work from one rule ID and revision, a caller-visible contract, its code and tests, and one real change or proposed requirement. Keep quoted material separate from the assignment. If the baseline is disputed, name the distinguishing test and give conditional alternatives only. If it is absent, request that rule's evidence before recommending a change.

## Compare the same cases

1. Identify the decision that may be exposed. For each caller list inputs they must supply, choices they make, failure cases they handle and details they can ignore. Cite paths, symbols and lines. Count only observed callers and mark coverage gaps.
2. Consider keeping the current boundary, making the smallest local change and moving the decision behind a different interface. Write a brief proposed interface comment for each changed option. Trace the same requirement and one failure through every option.
3. For each option list which callers change, which decisions move, what becomes private, and what new coupling or migration appears. Check retries, errors, compatibility, authorization and transaction scope when relevant. A forwarding function may preserve one of these guarantees.
4. Try a counterexample. If two callers need different outcomes for the same input, identify the legitimate source of that difference. Reject an option that breaks an existing promise unless a contract change was explicitly requested.
5. Prefer the smallest change that removes a decision from callers without creating a larger obligation. Keep the existing design when the comparison shows no clear gain. Distinguish predictions from measured outcomes.

## Example decision

A wrapper forwards a job ID unchanged. Removing it may be reasonable if the caller already knows the same interface and there is no other responsibility. Change just one fact. If the wrapper translates a storage error into the public retry result, deleting it moves error policy into every caller. Keep that translation behind one boundary or demonstrate where it moves.

## Return a proposal

Return the baseline ID and commit, alternatives, affected callers, preserved promise, strongest objection, regression test, rejection condition and recommendation. Mark tests as proposed unless a matching result is available. Leave source and snapshots untouched. Only the coordinating session can save a requested proposal note. A later decision to adopt it needs separate evidence.
