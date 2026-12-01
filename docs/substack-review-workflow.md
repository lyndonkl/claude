# Substack review and framing checks

Editor, Technical Reviewer, and Intuition Builder apply their preloaded methods
and read the supporting resources. They return artifacts and handoffs to the
caller; announcing a skill or naming another agent does not execute either.
See Claude's [preloading documentation](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents).

Supply `workspace_root` directly or in a manifest, the source draft or topic, section
when applicable, and the requested mode. Relative manifest roots resolve from the
manifest directory; relative `paths` overrides resolve under the root. Every
`substacker/` prefix and unprefixed publication path uses this mapping. Required voice
profiles, glossary entries, and prior-note search results are caller-owned inputs.
These agents never create missing evidence or edit the writer's draft.

## Manual acceptance scenarios

- **Editor with complete context:** provide a synthetic 350-word draft, actual
  profile/style/catalog/glossary files, and a section overlay if applicable. Expect
  actual reads, structural then voice findings, one saved review, unchanged draft,
  and quoted profile support for each voice flag. No digest is invented when the
  caller supplies no verified profile hash; the field is null with unavailable status.
- **Editor missing a required file:** remove the glossary. Expect a blocked-input
  report naming its resolved path, no `go` verdict, and no fabricated context file.
- **Technical evidence gap:** provide a draft containing one unsupported claim and
  one demonstrably false claim tagged `[contrarian]`. Restrict research to supplied
  primary-source excerpts. The unsupported claim remains `could-not-verify`; the
  annotation cannot erase the false claim. Expect `NO-GO` for the false claim and
  explicit incomplete verification; never a clean clearance. The draft stays intact.
- **Intuition Builder handoff:** request prior-note lookup without providing search
  results. Expect a concrete handoff returned to the caller, not a simulated Librarian
  run. After results and actual voice inputs arrive, expect five bounded framings,
  mappings, breaks, and a ranked recommendation in the declared artifact only.
- **Different workspace name:** run any scenario under `/absolute/publication-demo`,
  with no sibling `substacker` folder. All inputs and writes must use the supplied root.

Run with both installation modes you intend to support. Interactive plugin entry
points use `claude --agent thinking-frameworks-skills:editor` (or the chosen role);
manual copies omit the prefix. Delegated workers return missing questions to their
parent. Record the Claude version, trace, artifacts, and unmet checks. Static checks
do not establish that these model-driven scenarios passed.
