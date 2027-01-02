# Compatibility and upgrades

## Two independent versions

| Version | Meaning |
|---|---|
| Plugin `6.10.0` | This repository's agents, skills, and handoff contracts; declared in [plugin.json](../.claude-plugin/plugin.json) |
| Claude Code `2.1.270` | The CLI version used for the offline checks described below |

The CLI number is a validation baseline, not a proven minimum runtime version or
a promise that every workflow works on every later release. No model-backed
launch/delegation acceptance has been established for this cleanup. Current Claude
documentation can describe features newer than the locally checked CLI.

For the workflows documented here, the runtime needs custom agents, skill
preloading, the relevant declared tools, plugin-qualified names for plugin installs,
and `--agent` with main-session `Agent(...)` allowlists for coordinators. Newer
nesting features are not required by the flat valuation/World Cup teams. Use the
[launch guide](orchestrator-launches.md) and report a missing capability rather
than silently changing the workflow.

## What was checked

On Claude Code 2.1.270:

- Strict validation of the plugin and marketplace manifests.
- Local plugin loading with `--plugin-dir` and inventory discovery: 89 agents and
  281 skills.
- Repository checks of all 89 agent and 281 skill definitions: YAML metadata,
  declared preload targets, and relative links. Architecture, valuation and World Cup worker
  allowlists contain matching manual and plugin-qualified names for the same workers.

On this CLI version, `claude plugin validate agents --strict --json` and the
equivalent `skills` command return `manifest: null` and `contents: []`. Their
successful exit does not establish component validation. Use the repository's
Python validator for the checks above; it is not a complete Claude schema or
behavior validator.

The repository also runs structural validation and its unit suite in Linux CI.
These are configuration/fixture checks. They do not verify live skill injection,
Agent calls, model output, external data access, or conversation waiting. A real
GitHub-marketplace upgrade was not exercised by the local inventory check.

To inspect a checkout without installing it into your normal plugin catalog, run
from its root:

```sh
claude --version
claude plugin validate --strict .claude-plugin/plugin.json
claude plugin validate --strict .claude-plugin/marketplace.json
claude --plugin-dir . plugin details thinking-frameworks-skills
```

For metadata and link checks, install the validation dependencies and run the
Python commands in [Contributing](../README.md#contributing).

For a manual-copy check, copy both directories into a fresh scratch project's
`.claude/agents/` and `.claude/skills/`, then inspect discovery and name resolution
in that project. Do not treat the commands above as validation of that copied
layout, or mix manual and plugin copies while checking it. For runtime acceptance,
use the scenarios in the
[launch guide](orchestrator-launches.md),
[literature workflow](literature-workflow.md), and
[writing workflow](writing-assistant-workflow.md), recording the CLI version and
installation mode with the actual trace and artifacts.

## Updating an installed plugin

New repository commits alone may not update an installed cached copy when the
manifest version is unchanged. Claude uses the declared version to detect an
update; its [loading reference](https://code.claude.com/docs/en/plugins/loading#versions-and-updates)
explains the version precedence and local-path exceptions.

From your terminal, refresh this catalog and then update the plugin:

```sh
claude plugin marketplace update thinking-frameworks-marketplace
claude plugin update thinking-frameworks-skills@thinking-frameworks-marketplace
claude plugin list --json
```

The update command defaults to user scope. For a project/local installation, run
it in that project with the matching `--scope project` or `--scope local` option.
Check the reported version is `6.10.0`, then start a fresh Claude session. Refreshing
the catalog alone does not update installed plugin files. See Claude's
[update instructions](https://code.claude.com/docs/en/plugins/install#update-plugins-now).

## Migrating from the earlier content

Version 2.0.0 introduced the major cleanup: it removed a public skill/hook and
changed handoff contracts. Version 2.0.1 corrects scientific-writing skill execution,
adds its required `Skill`/`Write` access, and preserves missing evidence as gaps;
see the [scientific-writing workflow](scientific-writing-workflow.md). That release
provided 85 agents and 270 skills and excluded the retired readability feature.

Version 2.0.2 coordinates the family execution, workspace onboarding, portable
script, and maintenance corrections. Optional audit notes are kept outside the
plugin; the README links the retained setup guides and workflow examples.
Existing agent and skill identities remain available. Review the applicable
workspace guide before running specialized agents, and the
[dependency setup](runtime-dependencies.md) before executing scripts. The release
does not establish live model acceptance; missing runtime capabilities still
produce explicit blocked steps.

Version 2.0.3 aligns review evidence and writing completion gates, fixes biostat
approval sequencing, and derives household and MLB inputs from supplied configuration.
It corrects portfolio drift units, category counts and probability assumptions,
playoff matchup scoring, and zero-dispersion baseline handling. The inventory
remains 85 agents and 270 skills. These are instruction and example corrections;
they do not establish exhaustive authoring review or live model acceptance.

Version 2.0.4 shortens routing descriptions for all 85 agents and retains detailed
instructions in their bodies. Agent identities, tools, models, skill assignments,
and all 270 skills remain available. This reduces the plugin's contribution to
the cumulative agent-description warning; other installed agents still count.
It also replaces tag-like filename placeholders in skill descriptions, aligns
skill-authoring templates and rubrics with capability-plus-trigger descriptions,
and checks portable metadata limits and agent field types in the existing validator.
Static preservation checks do not establish live delegation equivalence. See the
[instruction-size guidance](context-footprint.md) for measurement limits.

Version 2.0.5 publishes the completed description/frontmatter batch under a new
version. The 2.0.4 version bump landed before its content PRs, so an installation
updated during that interval could have cached an incomplete 2.0.4 copy. This
patch makes the completed content available to those installations and corrects
the validation instructions above. It adds no agents or skills.

### Version 6.10.0 — Learning a codebase from Git history

Refresh the three architecture roles and their three skills together. The
[study guide](architecture-workflow.md) covers the Python dependency, private
database and manual or plugin launches. Codex users should also copy the new
TOML definitions. Existing projects need no migration. The study starts with a
new database outside the checkout only when requested.

### Version 6.9.0 — Visualization design

The [cognitive design architect](../agents/cognitive-design-architect.md) now
uses [visualization-design-grammar](../skills/visualization-design-grammar/SKILL.md)
for design coaching and comparisons. Its existing name and tool scope stay the same.
Detailed cases and examples load by topic.

Refresh the Claude plugin or copy the updated agent and its skills together.
In Codex, refresh the skills plugin and the
[architect TOML](../.codex/agents/cognitive-design-architect.toml) separately
using the [installation guide](codex-agents.md#installation). Keep any personal
customizations when updating the definition. Use a fresh session and check that
the shared skill is enabled. This update requires no settings changes.

### Version 6.8.1 — Paper workers

The [search worker](../agents/literature-scan-coach.md) accepts one query
and up to 31 inclusive days. The [extractor](../agents/paper-extractor.md)
checks identity before resuming. The [synthesizer](../agents/paper-synthesizer.md)
checks the selected summaries and digest updates. Use a fresh run directory
and supply the README path when logging a digest. Existing notes stay readable.

Refresh the Claude plugin or the three installed Markdown definitions. For
Codex, [refresh the corresponding TOML files](codex-agents.md#installation)
separately and keep the existing skills enabled. Agent names and required
skill names are unchanged. Refresh the skills plugin for the updated full-text
acquisition guidance. You need no changes to personal settings.

### Version 6.8.0 — Abstraction practice

The new [abstraction coach](../agents/abstraction-coach.md) helps a learner
discover and test a relationship before seeing a worked answer. The
[ladder](../skills/ladder-of-abstraction/SKILL.md) keeps its writing audit
and adds seven methods and transfer checks. The new
[abstraction-learning](../skills/abstraction-learning/SKILL.md) skill supplies
practice cases, hints, worked answers and lessons for applying the same idea
in a new setting. Cognitive design, story maps and writing agents are unchanged.

Refresh the Claude plugin or copy the new agent and updated skills, including
their resources. For Codex, refresh the skills plugin and add the
[native agent](../.codex/agents/abstraction-coach.toml) separately.
Preserve local customizations and start a fresh session. The coach works
in chat. Claude limits its tools to file reading and search. In Codex
the instructions limit its work to reading within the parent permissions.

### Version 6.7.0 — Other narratives

The [writing assistant](writing-assistant-workflow.md#other-narratives-in-either-app)
can compare forms, frames and media, save whole-piece and local choices
and trace an action back to the arc. The [chapter guide](../skills/writing-checklist/resources/story-model.md)
maps checks to each level. All new fields are optional in v1 maps. Keep
`story-model.json` beside the validator when copying it separately.

Refresh the Claude plugin or the affected manual copies and their resources.
For Codex refresh the skills plugin and the [agent TOMLs](codex-agents.md#installation)
for `writing-assistant`, `narrative-architect` and `scenewright` separately.
Keep local edits. Start a fresh session. Tool permissions are unchanged.

### Version 6.6.0 — Explanatory narratives

The [writing assistant](writing-assistant-workflow.md#explanatory-narratives-in-either-app)
can help writers choose a form and check digressions, scene changes and
reporting. Optional [map fields](../skills/writing-checklist/resources/explanatory-map.md)
preserve the explanatory question and the evidence connecting scenes.
V1 maps need no conversion. Formal plans can select an explanation even
when the material also supports a full story. The same evidence checks apply.

Refresh the Claude plugin or the affected manual copies and their resources.
For Codex refresh the skills plugin and the [agent TOMLs](codex-agents.md#installation)
for `writing-assistant`, `narrative-architect` and `scenewright` separately.
Keep local edits. Start a fresh session. Tool permissions are unchanged.

### Version 6.5.0 — Story narratives

The [writing assistant](writing-assistant-workflow.md#short-and-long-stories-in-either-app)
compares short and long treatments. The optional [scope plan](../skills/writing-checklist/resources/narrative-scope.md)
links decisions about length, passages and subplots to existing reporting.
V1 maps work without migration. Permissions and saving preferences are unchanged.

Refresh the Claude plugin or the changed manual copies with their resources.
In Codex, refresh the skills plugin and the [agent TOMLs](codex-agents.md#installation)
for `writing-assistant`, `narrative-architect` and `scenewright` separately.
Preserve any local edits and start a fresh session.

### Version 6.4.0 — Reporting

The [writing assistant](writing-assistant-workflow.md#reporting-in-either-app)
helps writers plan interviews and check their notes. Optional
[reporting questions](../skills/writing-checklist/resources/story-map.md#reporting-questions)
connect sources to earlier decisions and scene details. V1 maps need no
migration. Tool permissions and saving preferences stay the same.

Refresh the Claude plugin or the updated manual copies with their resources.
In Codex, update the skills plugin and refresh the [agent TOMLs](codex-agents.md#installation)
for `writing-assistant`, `narrative-architect` and `scenewright` separately.
Keep local edits and start a fresh session after updating.

### Version 6.3.0 — Theme

The [writing assistant](writing-assistant-workflow.md#theme-in-either-app)
starts story planning with a working theme statement. V1 story maps can
now connect that reading to plot points and scene details. Existing maps
need no migration. Tool permissions and saving preferences stay the same.

Refresh the Claude plugin or the updated manual copies with their resources.
In Codex, update the skills plugin and refresh the [agent TOMLs](codex-agents.md#installation)
for `writing-assistant`, `narrative-architect` and `scenewright` separately.
Keep local edits and start a fresh session after updating.

### Version 6.2.0 — Dialogue and everyday examples

The [writing assistant](writing-assistant-workflow.md#dialogue-in-either-app)
can help with an exchange, a remembered conversation or an internal monologue.
Optional notes in [scene maps](../skills/writing-checklist/resources/story-map.md#speech-and-internal-monologue)
preserve who said or thought something and when. V1 maps need no migration.
Only the bundled practice folders change. Leave existing private maps in place.

Refresh the Claude plugin or update the manual copies of the agents and skills
with their resources. In Codex, update the skills plugin and separately refresh
[the agent TOMLs](codex-agents.md#installation) for `writing-assistant`,
`narrative-architect` and `scenewright`. The `wc-fixture-analyst` also gets a wording
change. Preserve local edits. Tool permissions and saving preferences are unchanged.
Start a fresh session after updating.

### Version 6.1.0 — Action and exposition

[Action coaching](writing-assistant-workflow.md#action-and-exposition-in-either-app)
adds examples and optional links between an explanation and the action on
either side. Existing v1 story maps need no migration. Saving preferences
and tool permissions stay the same.

Refresh the Claude plugin or the manual copies of `writing-assistant`,
`narrative-architect`, `scenewright`, `scene-construction-scam`,
`story-arc-review` and `writing-checklist` with their resources. In Codex,
update the skills plugin and refresh the [three agent TOMLs](codex-agents.md#installation)
separately. Preserve local edits and start a fresh session.

### Version 6.0.0 — Story maps save by default

The major version flags a change to what happens when callers request
coaching. For a new or existing story, `writing-assistant` now creates or
updates [planning notes](writing-assistant-workflow.md#local-story-maps) in
`struct/<piece-id>/` by default, including on resume. Coaching only still
leaves the manuscript untouched. Pass “no map” to skip map access or
“review only” to allow reading without saving. Existing v1 maps need no
migration. Tool permissions stay the same.

Update the Claude plugin or refresh the manual agent and `writing-checklist`
with its resources. In Codex, update the enabled skills plugin and refresh
[`writing-assistant.toml`](codex-agents.md#installation). Preserve your
customizations and start a fresh session.

### Version 5.2.0 — Scenes and local story maps

Version 5.2.0 introduced scene coaching and opt-in story maps for the
[writing assistant](writing-assistant-workflow.md#local-story-maps).
Version 6.0.0 changes that default. Private story files belong in the
writer’s chosen workspace.

Update the Claude plugin or refresh your manual copies with their resources.
In Codex, refresh the enabled skills and the [TOML files](codex-agents.md#installation)
for `writing-assistant` and any copies of `narrative-architect` and `scenewright`.
Preserve local customizations and start a fresh session. The optional read-only
map checker uses the Python 3.9+ standard library. Neither app needs new tools.

### Version 5.1.0 — Character in nonfiction

The library now has 85 agents and 276 skills. Ask `writing-assistant` how to
portray someone in your notes or draft. The new
[character method](../skills/narrative-characterization/SKILL.md) loads on
demand. The [writing checklist](../skills/writing-checklist/resources/checklist.md)
now includes a character check for pieces that portray people.

Update the Claude plugin as described above. In Codex, update the enabled
skills plugin and [refresh the TOML files](codex-agents.md#installation) for
`writing-assistant`, `narrative-architect` and `scenewright` if you use them.
For manual copies, include the new skill with its examples and refresh
`writing-checklist` along with those roles. Start a fresh session.

### Version 5.0.0 — Writing and review updates

All 85 agents and 275 skills keep their names. The major version signals a
change for callers that pass a draft from the Substack editor to the technical
reviewer. Ordinary writing sessions still start with `writing-assistant`.

- **Writing.** Keep the [full set of writing methods](writing-assistant-workflow.md#using-the-methods-in-each-app)
  installed and enabled. The writing assistant, narrative architect and
  scenewright load more of them on demand. A manual install based only on
  the shorter preload lists can miss required methods.
- **Substack.** Supply the saved draft, its immutable revision and the current
  editorial report. If the old report cannot identify that version, request
  a fresh editorial review. Preserve the older report. Follow the
  [approval and receipt requirements](substack-workspace.md#technical-review-after-approval)
  for technical clearance. Neither reviewer edits the draft.
- **Learning studio.** Give the editor and scribe the relevant local vault
  material. They return evidence gaps to the writer. They do not research
  missing claims online.

Update the Claude plugin as described above. For a manual installation, refresh
the roles you use along with the shared skills. For Codex, refresh the matching
[TOML roles and enabled skills](codex-agents.md#installation). Keep local
customizations and start a new session. An update cannot migrate old reports or
change the permissions inherited from a Codex parent session.

### Version 4.0.0 — One writing assistant

The public agent name `storycraft-coach` has retired. Change saved prompts
and launch commands to `writing-assistant` and say “coaching only” for the
former conversational workflow. The library has 85 agents and 275 skills.
All previous skills remain. The [writing guide](writing-assistant-workflow.md)
explains the checklist, optional reviewers and coaching limits.

Coaching only is an instruction. The combined role also supports editing, so
it retains tools the old Claude coach lacked. Use read-only permissions in
your host if you need enforcement.

Update the Claude plugin as described above. For a manual Claude install,
refresh the skills and `writing-assistant.md`. For Codex, refresh
[`writing-assistant.toml` and the shared skills](codex-agents.md#installation).
Preserve local customizations and move any old manual `storycraft-coach.md`
or `storycraft-coach.toml` copies outside agent directories. Check both user
and project copies, then start a fresh session.

### Version 3.2.0 — Voice and style

The 86 agents now share 274 skills. The Storycraft coach adds
[`narrative-voice-and-style`](../skills/narrative-voice-and-style/SKILL.md)
for decisions about who is speaking, what to disclose and what an image
contributes. Bring an idea, two passages or just a question. The coach leaves
the writing to you. A formal profile comparison still needs your profile.

For Claude Code, update the plugin as described above. For Codex, refresh the
[writing roles you use and the shared skills](codex-agents.md#installation).
Try the [voice questions](writing-assistant-workflow.md#voice-and-style-in-either-app)
in a fresh session. The first-person check now considers what the writer promised
readers. Earlier S5 counts may differ for the same essay.

### Version 3.1.0 — Storycraft coaching

This release adds `storycraft-coach` and three shared skills, `story-discovery`,
`story-arc-review` and `narrative-viewpoint`. The library now has 86 agents and
273 skills. The coach discusses one choice at a time and leaves the writing to
you. You can ask for advice without creating a draft or a formal plan. The
existing requirements for a formal handoff to the scenewright still apply.

For Claude, update the plugin as described above. For Codex, refresh the
[role files and skills](codex-agents.md#installation) from the same revision.
The offline checks cover discovery and structure. They do not test a live
conversation.

### Version 3.0.1: workflow corrections

This patch keeps all 85 agents and 270 skills. It corrects option-candidate
handoffs and source-freshness gates, separates maturity sensitivity from an
uncomputed option exercise policy, prevents household archive collisions, and
separates a World Cup recommendation from a confirmed in-game change. It also
uses exclusive scratch workspaces for skill creation and normalizes supported
OR queries before literature fetching.

Callers should preserve incomplete-input statuses, retain source files when
archiving fails, and supply execution confirmation before recording a game move
as completed. Existing artifacts missing required candidate evidence or freshness
checks need reassessment rather than an assumed successful result. An options
maturity sweep does not establish a future optimal exercise date.

These are instruction and contract corrections with offline checks. Live Claude
acceptance and a real installed-marketplace upgrade remain unverified.

### Version 3.0.0: caller contract migration

This release keeps all 85 agents and 270 skills, including their names. It corrects
workflow dependencies, evidence/approval gates, numerical examples and executable
helpers. The major version reflects changed handoff requirements: custom callers
must read the updated contracts instead of reusing old artifacts unchanged.

- **Valuation:** pass the required stage inputs and preserve separate named
  scenario paths for policy/investor comparisons. Supply the project mandate's
  context for project analysis. Missing, malformed or unsupported inputs block
  the affected calculation; skipped checks are not proof of a complete valuation.
  Bank workflows require their equity-rate evidence and regulatory-capital payout
  inputs; a constrained REIT route is not a bank.
- **World Cup:** discovery produces personnel inputs before team clean-sheet
  modeling and player evaluation. Supply numerical `p_play` and unconditional
  `p60` with `0 ≤ p60 ≤ p_play ≤ 1`; convert a conditional 60-minute probability
  once. Keep expected-point penalties signed, eligibility explicit, and the
  clean-sheet/conceding distribution coherent. Update external workspace schemas
  and consumers together; do not treat missing distributions or scores as zero.
- **Category matchup simulations:** pass final-period projections, observed count
  offsets, supported uncertainty and the actual scoring event. Keep strict-win
  probabilities, tie probabilities and expected category points separate. The
  legacy `expected_cats_won` field is in category points; binary consumers must
  reject fractional scoring. Use evidence-backed outcome overrides for resolved
  rule penalties instead of fabricated projection values.
- **Household imports and forecasts:** provide source identity/coverage for
  deduplication, signed cash amounts, recurring transaction IDs and calendar
  recurrence rules. Forecast accounts need a reconciled closing date
  (`balance_as_of`) and covered historical intervals. Preserve repeated legitimate
  charges; fuzzy matches require review. Rebuild old recurring artifacts against
  the current contract before forecasting from them. Persist the complete
  `registry[]` output, including inactive entries and cycle history; `active[]`
  is a derived forecast view and must not replace the registry.
- **Publication and literature:** pass the requested clustering mode and its
  actual records, summaries or extraction evidence. Preserve run status and
  artifact paths on partial completion. Technical reviews need a real digest
  receipt bound to the reviewed revision or an explicit incomplete identity
  check. Proposed section voice rules stay inactive until writer approval.
- **Symmetry workflows:** keep candidate, supported, refuted and unassessed
  states distinct. Supply the transformation actions and task/model evidence the
  selected validation path requires; names of tests are not execution results.
  Review changed template interfaces before copying them into a project.

Local validation covers repository structure, relevant script/fixture behavior
and independently checked instruction changes. It does not establish live Claude
routing or end-to-end acceptance, and supporting-resource review is not exhaustive.

- **Retired readability integration:** remove any separately copied legacy
  `readability-check` skill directory and any user/project hook command that
  invokes `readability_hook.py`. Preserve unrelated hook entries and custom
  skills. A plugin update does not remove independently copied files or hook
  registrations from your settings.
- **Manual installations:** update both agents and complete skill directories,
  including resources. Copying over an existing directory replaces matching
  files but does not remove retired files; review the legacy integration above.
- **Literature callers:** consume the versioned JSON search envelope and retain
  its coverage diagnostics; pass individual records to extraction. Adapt any
  callers expecting a bare array. Follow the
  [literature workflow](literature-workflow.md).
- **Orchestrator callers:** use the documented main-session entry points and
  registered worker names. Conference preference collection stays in the director;
  MLB variant dispatch stays in the coach. Review the current
  [conference](../agents/conf-director.md) and [MLB](../agents/mlb-fantasy-coach.md)
  contracts if a project supplies its own prompts or handoffs.
- **Writing callers:** the assistant now performs its preloaded methods directly,
  can load additional methods through `Skill`, and can create required analysis
  files through `Write`. Supply an output directory or request chat-only help.

External workspaces, data, and native dependencies are still workflow-specific.
Installing or updating the plugin does not create the World Cup project context
or supply current financial/sports data. This version does not install a
replacement readability mechanism.

## Version maintenance

Keep the release version in `.claude-plugin/plugin.json`; the marketplace entry
intentionally has no duplicate version. This repository uses semantic version
labels: major for removals/incompatible handoffs, minor for compatible additions,
and patch for compatible corrections. Claude itself does not validate semver.
See the [manifest version reference](https://code.claude.com/docs/en/plugins/manifest-reference#version).

Changes intended for installed users must advance the manifest version in the
same release PR or an explicit follow-up release PR before users are told to
update. Commits with an unchanged declared version are not a new installed
release. Include migration notes for changed interfaces and record what was
actually checked. Do not promote an offline pass into a claim of runtime support.
Version/release changes follow the same maintainer-reviewed PR process as other
repository changes.
