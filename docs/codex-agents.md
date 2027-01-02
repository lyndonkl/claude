# Using the agents in Codex

The 89 roles in `agents/` have native counterparts in `.codex/agents/`, with the
same names and skill dependencies. Claude keeps its Markdown definitions; Codex
uses standalone TOML files with `name`, `description`, and
`developer_instructions`. These are custom subagents, separate from repository
guidance in `AGENTS.md`. See OpenAI's [custom agent format](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents).

## Installation

Use a current local Codex app, CLI, or IDE client that supports standalone custom
agents. An isolated discovery check with CLI `0.179.0` and an expanded
temporary skill catalog budget found 86 roles and 277 skills in the prompt.
A separate focused check on the same CLI used `codex debug prompt-input`
in a temporary study workspace. It listed all three architecture roles
and five skills with the default catalog budget. These checks cover discovery
only. Earlier clients may work.

When working in this repository, Codex can discover the project definitions in
`.codex/agents/`. To use them across projects, run these commands **from this
repository's root**:

```bash
mkdir -p "$HOME/.codex/agents"
cp .codex/agents/*.toml "$HOME/.codex/agents/"
```

This replaces personal definitions with matching filenames. Inspect or back up
your own same-name customizations first. To install only selected roles, copy
their TOML files instead of the wildcard. For another project, copy them into
that project's `.codex/agents/` instead. Keep worker roles needed by any selected
coordinator. Open a fresh Codex session and confirm the requested role is
available before depending on it.

For [architecture studies](architecture-workflow.md), copy
`architecture-guide.toml`, `architecture-cartographer.toml` and
`architecture-reviewer.toml`. Enable `architecture-study`, `architecture-history`,
`architecture-contracts`, `architecture-views` and `architecture-redesign` with
their resources. Start with `$architecture-study` in the main chat. The parent
loads the methods, provides their relevant text to these roles, dispatches
workers and owns the database. The guide advises on scope and planning. Add `abstraction-coach`
for guided predictions and `cognitive-design-architect` for diagram critique
with their respective skills if needed.

For abstraction practice, copy [`abstraction-coach.toml`](../.codex/agents/abstraction-coach.toml)
and enable `ladder-of-abstraction` and `abstraction-learning` with their resources.
Try “Use `abstraction-coach` to help me compare two records. Give me a hint
and wait for my guess.” If a delegated exchange pauses, pass the same case
and your answer back through the main chat. No personal settings change is needed.

For writing, copy or refresh `writing-assistant.toml` and enable the matching
shared skills, including `writing-checklist`, `narrative-characterization` and
`scene-construction-scam` with their resources. If you use the two narrative specialists,
refresh `narrative-architect.toml` and `scenewright.toml` as well.
The [writing guide](writing-assistant-workflow.md) covers the three starting
methods, twelve on-demand methods and optional reviewers. Try its
[scene and map examples](writing-assistant-workflow.md#local-story-maps)
in a scratch folder. Updating a skills plugin leaves separately copied
agent files unchanged. For a new or existing story the writing assistant
now maintains a local map under `struct/` by default. If you want no map
access, include “no map” in the request you pass to the agent.

If you previously copied `storycraft-coach.toml`, check your personal and
project agent folders for customizations and move that file outside discovery
after migration.
Copying the updated files leaves old names in place.

When upgrading from a release before 5.0.0, refresh `editor` and
`technical-reviewer` together if you use [Substack reviews](substack-workspace.md#reviewing-successive-drafts).
For the learning workflow, refresh `biostat-editor` and `biostat-scribe` too.

The existing skills plugin does **not** automatically install these native
agent files. Keep this library's skills enabled in the parent session. Codex
subagents inherit that skill catalog; the parent or worker reads the enabled methods
before applying them. For workers with the shell disabled the parent sends
the needed method text directly. There is no Claude-style preload array in the
TOML. If skills are not installed, follow OpenAI's [skill discovery and
installation guidance](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills),
using this repository's `skills/` collection. Avoid installing duplicate copies
when the plugin already supplies them.

Codex may abbreviate the initial skill list even when more skills are installed
and enabled. In an earlier offline check with CLI `0.169.0-alpha.11.1`,
`skills/list` included all 270 skills in that release, while the default prompt
listed only part of the collection. If needed,
OpenAI documents an [initial-list budget setting](https://learn.chatgpt.com/docs/build-skills)
you can opt into in your Codex `config.toml`:

```toml
[skills]
max_context_tokens = 10000
```

Merge this key into an existing `[skills]` table rather than duplicating it.
This raises the initial catalog's context budget; it does not enable disabled
skills or preload their bodies. The earlier check listed all 270 with this
setting. You can also keep a smaller enabled collection. When a required method
is omitted, the agent must resolve an actually enabled catalog entry or ask the
caller for its verified path; file presence alone does not establish enablement.

Use agents and skills from the same library revision when possible. Resolve
generic names such as `skill-creator` to this library's catalog entry, not an
unrelated system skill. A copied agent file does not provide workspace data,
external services, native dependencies, or the `knowledge/` corpus. For a role
that needs cross-skill scripts or knowledge, supply the absolute library
checkout and skills roots. Its consumer workspace and output directory are
separate inputs; it must not infer them from its installation path.

## Working with a role

Ask for a named role and a bounded deliverable in your normal Codex chat:

> Use `writing-assistant` in coaching only. Help me decide whose experience to
> follow. Relay one question at a time. Carry my mode and answer into the next turn.

> Use `writing-assistant` to check this draft. What am I missing? Keep the
> review here in chat. Leave my files alone.

> Use the `biostat-editor` agent to review this draft's structure. Return
> suggestions and line references. Do not modify the draft.

> Use `paper-extractor` for pass 1 of this paper record. Here are the record,
> output root, and ISO week tag. Return its extraction path or the missing input.

Codex selects a registered custom role when spawning it. A name in a progress
message is not proof that it ran. If your client does not expose that role or a
needed capability, resolve the installation or keep the limitation explicit.

For coaching and discussion, keep the conversation with you. You can ask the
main chat to read a role's `developer_instructions` and use them as task
guidance for one lesson or question. That is ordinary prompt guidance, not a
native agent-mode switch. There is no equivalent `codex --agent` launch in the
tested CLI. Do not copy the Claude launch commands from the original agents.

For a complete workflow, explicitly request the coordinator and its specialist
work. A coordinator uses actual delegation capabilities and registered worker
names, then verifies their artifacts. If nested delegation is unavailable, it
returns the next worker handoff for the parent to dispatch. Questions and
approval requests return to the parent conversation; pending answers keep
dependent stages incomplete. A worker does not fabricate user replies or run a
whole pipeline merely because its instructions describe one.

## Runtime differences

- Model and reasoning settings are inherited; the files do not map Claude model
  aliases to a guessed OpenAI model.
- The parent controls the sandbox and approvals. The three architecture
  TOMLs also turn off shell, apps, memories and the permission-request tool
  using [supported feature reductions](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema).
  This leaves the parent responsible for file access and command execution.
  The instruction to use only supplied evidence is behavioral. Inherited
  MCP access and filesystem restrictions still require parent controls.
- Shared skills retain their domain methods, scripts, and output contracts.
  Claude-specific tool examples are performed through actual Codex capabilities;
  they do not create a `Skill` tool or justify starting Claude.
- Required method/resource failures are reported. Skill-name parity does not
  imply that an external service, package, or dataset is present.

## Maintenance and checks

Each TOML includes source-path, source-hash, and required-skill comments. These
are repository provenance, not runtime configuration. After editing a Claude
definition, review its Codex counterpart before updating the hash; copying the
new hash alone does not establish equivalent behavior.

With Python 3.11+ and `scripts/requirements-validation.txt` installed, run:

```bash
python3 scripts/validate_codex_agents.py
```

The validator accepts three required strings and an optional `[features]`
table limited to documented false-valued switches. It rejects Claude tool
lists, preload arrays and per-role sandbox settings.

This checks the complete one-to-one inventory, native fields, source drift,
declared skill bindings, and obsolete launch syntax. `--allow-partial` checks
present ports during staged PR review; CI uses that mode so independent family
PRs can be reviewed before the whole collection lands. The default command is
the complete-inventory check. Neither mode proves semantic equivalence.

The initial port also received source-to-native review and offline CLI discovery
checks. These do not establish live skill reads, user interaction, delegation,
or end-to-end results. Run a representative bounded task before relying on a
role in your workspace. Authoring follows OpenAI's [prompting guidance](https://developers.openai.com/api/docs/guides/prompt-engineering)
and [subagent guidance](https://learn.chatgpt.com/docs/agent-configuration/subagents);
model-specific advice is applied only where relevant.
