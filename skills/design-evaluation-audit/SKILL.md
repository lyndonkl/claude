---
name: design-evaluation-audit
description: Reviews an existing interface, chart, dashboard or design alternative for usability and integrity. Use for a critique, quality audit, comparison or prioritized fixes.
---

# Design review

Start with the intended reader, decision, artifact and available evidence. Use the supplied brief. If context is missing, qualify the affected finding. Keep the scope requested, from a single comparison to a full audit.

## Match the review to the claim

For a quick critique, identify what draws attention first, what the reader must remember and what conclusion they can recover. For a systematic review, open the relevant reference relative to this skill.

- **Interface or content.** Apply the [cognitive checklist](resources/cognitive-checklist.md). In a full review cover visibility, hierarchy, chunking, simplicity, memory support, feedback, consistency and scanning. Record pass, partial, fail or unassessed with reasons. Treat scan paths and timing heuristics as hypotheses to test in context.
- **Chart or dashboard.** Use the [visualization audit](resources/visualization-audit.md). Separate evidence for the real need, the data and task, the visible representation and the computation. In a scored audit rate clarity, efficiency, integrity and aesthetics from 1 to 5 with evidence. A pass requires an average of at least 3.5 and every score at least 3. Leave unsupported criteria unassessed and withhold the overall pass when a score is missing.
- **Combined review.** Use both references for the affected parts and merge duplicate findings. For alternatives, compare the same task and data under the same conditions.

A screenshot can reveal a misleading baseline. It cannot establish response time, keyboard behavior or what a reader actually understood. Distinguish inspection, measured results and proposed tests. A review does not certify accessibility or replace user testing.

## Deliver a prioritized fix

For each material issue, cite the evidence, likely impact, proposed change and a check that would show whether it helped. Include effort when it can be estimated. Prioritize critical integrity failures and blocked tasks, then high-impact confusion, medium usability issues and low-priority polish. Check fixes against other dimensions before reporting improvement.

Use `cognitive-fallacies-guard` for a targeted integrity review, `cognitive-design` for underlying perception and `visualization-design-grammar` for deriving a new visual design when those methods are available and relevant. Stay within the caller’s permissions.
