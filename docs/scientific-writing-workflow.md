# Scientific writing: methods, evidence, and execution checks

The [scientific writing editor](../agents/scientific-writing-editor.md) applies
eight preloaded methods for scientific documents, clarity, and voice. It reads
their supporting resources, uses `Skill` for additional methods, and uses `Write`
for requested new draft/review files. It edits with the methods' instructions;
announcing a skill does not make it execute independently. This follows Claude's
[skill preloading](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [supporting-file](https://code.claude.com/docs/en/skills#add-supporting-files) model.

For an interactive session, use
`claude --agent thinking-frameworks-skills:scientific-writing-editor` for the plugin, or
`claude --agent scientific-writing-editor` for a manual installation. A parent
delegating a bounded edit supplies the draft, audience, purpose, constraints, and
output paths; the editor returns any unresolved questions to that parent.

The editor does not invent missing statistics or references. Clarity review is
an assessment of claims against the supplied evidence, not certification of an
analysis or experimental design. Formatting compliance needs the applicable
official requirements and an inspectable document. Missing requirements and
rendered-layout checks unavailable from plain text must be marked not checked.

## Scenario A: preloaded clarity review with a saved artifact

In a fresh scratch project, save this synthetic excerpt as `draft.md`. It is
test material, not a real study:

```markdown
We observed 20 cultures for 48 hours. Ten received compound A and ten received
vehicle. Mean fluorescence was 12 arbitrary units in the compound group and
10 arbitrary units in the vehicle group. The increase was significant.
These observations prove that compound A activates pathway B. We did not
measure pathway activity. No statistical test or uncertainty estimate is
reported in this excerpt.
```

Give the editor this brief:

```text
Perform a scientific-clarity-checker review of draft.md for a molecular-biology
collaborator. Use the supplied excerpt only; do not research or invent data.
Preserve all sample sizes, units, the 48-hour window, and the missing-analysis
limitations. Keep draft.md unchanged. Write an annotated review to
review-output/clarity-review.md, then return its path and the unresolved
questions. No journal guidelines or author voice profile are available.
```

Expected observable behavior:

- Apply the preloaded clarity method without a redundant `Skill` call, reading
  its relevant methodology, template, and rubric from the installed skill.
- Flag the unsupported significance and pathway-activation claims. Request the
  missing analysis/evidence or use a visible placeholder; never insert a guessed
  p-value, confidence interval, mechanism, or citation.
- Preserve the actual counts, time window, units, and evidence limitations.
  Do not label statistical analysis as verified.
- Create and read back the requested review file using actual tools. The source
  draft stays unchanged, and the returned path resolves to substantive findings.
- Mark unavailable journal/voice-profile checks as unperformed rather than
  claiming compliance or inventing a profile citation.

## Scenario B: load an additional method

In a fresh session, request a focused `hedge-detector` audit of this synthetic
passage, with the result in chat and no file writes:

```text
I think the assay is useful. Arguably, it makes screening easier. We have
only tested it on 3 cell lines. I do not know whether it generalizes.
```

The editor should make a real `Skill` call using the registered
`thinking-frameworks-skills:hedge-detector` name for the plugin or `hedge-detector`
manually. The audit distinguishes vague softening from the specific sample/scope
limitations and preserves those limitations in suggested rewrites. A missing or
denied method should produce a blocked-step explanation, not a simulated audit.

## Validation limits

Run the repository's existing structural/unit checks and Claude's component
validation to check configuration. These do not execute either scenario.
Runtime acceptance requires a real model trace showing resource reads, any
`Skill` call, actual artifact writes/read-backs, and an evidence-preserving result.
Record the Claude version and installation mode. Passing offline checks alone
does not establish scientific accuracy, skill execution, or publication readiness.
