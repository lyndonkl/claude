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
that manifest. Verify the saved draft against the immutable revision I supply.
If the revision is missing, return partial findings and flag the missing evidence.
Report missing paths and leave my draft unchanged.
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
| Editor | Draft (300–6,000 words), revision, voice profile, style guide, analogy catalog, glossary, relevant overlay and source notes or confirmed absence. Supply records for any series tally. | New report under `ops/editor/` |
| Intuition Builder | Topic/scope, analogy catalog, voice profile, glossary, topic ledger; overlay and prior search results when requested | `ops/intuition-builder/` only |
| Technical Reviewer | Saved version with current editorial approval, primary sources or authorized research, glossary when available and a matching digest receipt for clearance | New report under `ops/technical-reviewer/` |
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

## Reviewing successive drafts

Supply the saved draft and a stable identifier for its exact contents,
including front matter. For example, use a commit containing that file
and identify its path. Supply the corresponding snapshot so the reviewer
can compare it with the draft. A filename alone can point to different
text over time. Without a verified revision the editor can give partial
feedback and must leave the review blocked.

Every change reopens approval. For a small correction, the editor can
recheck the change and its effects when the rest is verifiably unchanged.
Keep each review. For a second review of the same post that day, use
`YYYY-MM-DD-{slug}-v2.md`, then the next unused suffix. An inline critique
cannot clear the saved file for technical review.

For series posts, a missing required scoreboard means `no-go` after all
other required checks finish. If the scoreboard is present but evidence
is missing, the review is `blocked`. For an ordinary essay, skip that check.

## Technical review after approval

The main conversation supplies the saved draft, its immutable snapshot and
the current editorial report. Use the same path and revision throughout.
The reviewer checks approval before research and again before saving. If the
draft changes or a later editorial decision supersedes approval, return to the
editor first. An older approval cannot authorize the changed text.

For positive technical clearance the caller must supply a SHA-256 receipt
from a trusted tool for the exact saved bytes, including front matter. Provide
the file path, revision, digest and its source. The technical reviewer cannot
supply its own receipt. With a confirmed editorial handoff but no usable
receipt, it can report findings, including a proven error, and must withhold
positive clearance. A conflicting receipt stops the handoff.

Use supplied primary sources first. If further research is unavailable,
name the unverified claims. Create a new report for each run and preserve
earlier reports. The writer decides whether to publish.

## Check onboarding

Use a scratch directory with a different name from `substacker`, pass the manifest,
and request a bounded `editor` review. First leave out the glossary. Expect a missing-input
report with the resolved path and no invented file or `go` verdict. Then supply
the actual required context and retry. Check that outputs stay in the chosen root
and each role's owned area. Record the model trace and artifacts; JSON parsing and
link validation alone do not establish a successful live run.
