# Bring your own Substack publication workspace

Installing this plugin provides methods and agents. It does not provide a writer's
corpus, voice profile, analytics, publication credentials, or scheduled jobs.
The nine Substack agents use an external filesystem workspace. Existing
`substacker/` paths describe its logical layout; the directory can have any name.

## Supply a root and the requested task

Copy and edit the [example manifest](../examples/workspaces/substack.example.json)
beside your publication directory. This is plain task input, not Claude settings
or an automatically loaded plugin configuration. Pass its absolute path explicitly:

```text
Use /absolute/project/publication-workspace.json as the workspace manifest.
Run editor on corpus/drafts/example.md. Resolve all publication paths through
that manifest. Check required inputs first; report missing paths instead of
creating personal context or issuing a review verdict. Do not modify the draft.
```

The input contract is:

| Field | Meaning |
|---|---|
| `schema_version` | `1` for this example contract |
| `workspace_type` | `substack` |
| `workspace_root` | Absolute path, or a path relative to the manifest's directory |
| `author` | Writer-chosen identifier and display byline; never assume the maintainer's identity |
| `timezone` | Writer's timezone for cadence dates; does not create a schedule |
| `paths` | Optional logical-path overrides; relative targets resolve under the resolved root |

A direct absolute `workspace_root` is sufficient when the conventional layout is
used. Map files by their logical names, such as `shared-context/voice-profile.md`.
For the example manifest stored at `/absolute/project/publication-workspace.json`,
the root becomes `/absolute/project/publication-demo` and the profile becomes
`/absolute/project/publication-demo/profiles/voice-profile.md`. Resolve first, then
check that each required input exists. A mapped path grants no additional write
permission; role-specific write restrictions still apply.

For interactive plugin use, launch the selected role with, for example,
`claude --agent thinking-frameworks-skills:editor`; manual installations omit
the namespace. Pass the same manifest and bounded brief to a delegated worker;
missing-input questions return to its parent.

## Populate only the inputs your task needs

All paths below are logical paths under the resolved publication root.

| Role | Inputs to supply | Owned output area |
|---|---|---|
| Librarian | Requested inbox items or searchable corpus; topic ledger/vocabulary; existing ingest state when present | Seeds, topic ledger, processed inbox, librarian reports |
| Editor | Draft (300–6000 words), voice profile, style guide, analogy catalog, glossary; section overlay when applicable; series scoreboard when needed | `ops/editor/` only |
| Intuition Builder | Topic/scope, analogy catalog, voice profile, glossary, topic ledger; overlay and prior search results when requested | `ops/intuition-builder/` only |
| Technical Reviewer | Near-final draft, glossary, primary sources or permitted research access; any voice-check inputs if requested | `ops/technical-reviewer/` only |
| Curator | Published bodies, section map, goals, audience notes, topic ledger, dated prior reviews; profile inputs for overlay derivation | Section map/profiles/overlays and `ops/curator/` |
| Growth Analyst | Authorized aggregate CSV/dashboard source, historical exports, publication metadata, section map, goals, audience notes, expected CSV headers | Stats archive, `ops/growth-analyst/`, append-only audience notes |
| Growth Strategist | Goals, section map, audience notes, topic ledger, dated weekly reports and Curator reviews, published metadata | `ops/growth-strategist/` only; goals edits are proposals |
| Trend Scout | Watchlist URLs, topic ledger, goals, voice profile, prior digests, corpus metadata | `ops/trend-scout/` only |
| Distribution Translator | Published essay and URL, author byline, voice profile, applicable overlay/section/visual context, audience notes and glossary | `ops/distribution/` only; posting stays manual |

No empty stub counts as a real profile, baseline, review history, or source. Missing
history should trigger the relevant cold-start/cadence behavior. Missing required
files should produce their resolved paths, why they are needed, and the task that
can resume after they arrive. A caller may authorize a narrower task, but the agent
must report checks it did not perform.

## Small public examples

- [Voice profile](../examples/workspaces/substack/voice-profile.example.md): synthetic
  rules usable for a scratch review; replace with the writer's actual approved profile.
- [Topic ledger](../examples/workspaces/substack/topic-ledger.example.md): zero-count
  starter structure, not fabricated publication history.
- [CSV header schema](../examples/workspaces/substack/stats-schema.example.json): the
  bundled ingest method's expected fields. Place an adopted version at the manifest's
  `.schema-expected.json` target. A real export may differ; review header drift before
  continuing. This file contains no analytics or subscriber records.

The bundled workflows contain opinionated voice and distribution presets. Review
them with the writer before adopting them. If the actual profile conflicts with a
method's preset, report the conflict and request the writer's decision; never pretend
the example profile describes the writer. File lookup does not silently customize
every underlying method.

The Chrome tools listed by Growth Analyst are optional runtime integrations. Use
manual aggregate exports when they are unavailable or manual mode is requested.
Do not supply passwords in a manifest. Preserve source exports unless the caller
explicitly requests a verified move or a retention action. Weeklies and quarterly
cadences require a separate caller/scheduler; installing this plugin starts none.

## Check onboarding

Use a scratch directory with a different name from `substacker`, pass the manifest,
and request a bounded review. First leave out the glossary: expect a missing-input
report with the resolved path and no invented file or `go` verdict. Then supply
the actual required context and retry. Check that outputs stay in the chosen root
and each role's owned area. Record the model trace and artifacts; JSON parsing and
link validation alone do not establish a successful live run.
