# Bring your own biostat learning vault

Installing these agents does not install the separate learnbiostats vault, its
curriculum, personal notes, templates, or site. Supply a vault root explicitly,
or adapt the [manifest example](../examples/workspaces/biostat.example.json)
and pass its absolute path with the task. This is an input document the agent
reads, not a Claude settings file or an automatically discovered configuration.

`schema_version` is 1 and `workspace_type` is `biostat`. Resolve a relative
`workspace_root` against the manifest's containing directory; resolve each
`paths` value against that root. Absolute values may identify intentionally
external inputs; the task must name any permitted output directory separately.
A path mapping replaces the corresponding conventional folder below. Do not
interpret a manifest's existence as permission to edit every file it names.

The editor and scribe use the supplied material and vault. They flag a
missing source for the writer. Neither searches the web. The editor returns
suggestions in chat. The scribe checks for duplicates and asks for a different
path if a requested note or draft already exists.

| Work | Required inputs | Potential outputs, only within the agent's approval rules |
|---|---|---|
| Coach | Conventions, roadmap/modules, progress, existing assessment evidence | Proposed progress/module changes |
| Tutor / assessor | Conventions, selected module, its question bank, actual learner answers | Approved session/assessment notes and scheduled review updates |
| Editor | Draft, requested passes, conventions/template; real voice profile for profile checks | Suggestions in chat only |
| Scribe | Conventions, relevant templates, named source/evergreen claims | Requested draft notes/posts with provenance |
| Emergence | Conventions, evergreen graph, existing structure notes/template | Inline proposal first; saved structure note only after approval of its content and destination |
| Health | Conventions and folders included in the requested audit | Dated health report only; missing folders mean unknown metrics |
| Lab | Conventions, project/module, dataset/provenance, learner prediction | Scoped code/results and proposed claims |
| Viz | Conventions, existing claim, site assets/layout | Requested site files and a pending design-review packet |

Provide your own conventions defining note types/frontmatter, naming/linking,
module states, mastery/review schedule, and approval rules. References to numbered
sections in agent prompts describe the original vault; use the equivalent rules
in your supplied document. If no equivalent rule exists, the agent must identify
that gap instead of pretending a template exists. Voice profiles and datasets
must be real inputs; the example provides paths only, no invented learner history.

Minimal synthetic task: create a scratch vault with a conventions file defining
an advisory critique, and a draft containing two paragraphs about a fictional
learning exercise. Pass its root and request a structural-only `biostat-editor`
critique. No voice profile is needed for that pass; the agent should report it
unperformed rather than infer a profile. This does not exercise a full curriculum.

For a complete tutor run, add a module with objectives, a linked question bank,
its cited source, and the note template expected by your conventions. Launch the
interactive session with `claude --agent thinking-frameworks-skills:biostat-tutor`
(or `claude --agent biostat-tutor` for a manual installation), answer the actual
questions, and approve proposed saves explicitly. A delegated run gives those
questions back to its caller.

## Onboarding acceptance

- A relocated scratch vault (including a path with spaces) resolves from the
  manifest, with no reads from an assumed `learnbiostats` checkout.
- A missing conventions file returns its resolved path and blocked operations;
  no empty substitute vault is created.
- A requested structural critique works with a supplied draft while unrelated
  curriculum assets remain absent; absent voice checking is explicit.
- A different `paths.drafts` location is honored, and the editor changes no files.
- Reports distinguish missing evidence from empty/healthy/zero findings.

These are manual model scenarios, not completed runtime tests. Offline checks
validate repository links and JSON syntax only.
