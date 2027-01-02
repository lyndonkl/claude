# Learn a codebase from its first working feature

Start with one action a user could take in an early version. Follow the decision
that made it work through later changes. You can start without knowing any of
today's component names.

## Start a study

Use a local Git checkout with the history you want to study. For a persistent
study, choose a private directory outside both the checkout and the plugin.
The default for a checkout named `example` is a sibling directory named
`example.architecture-study` containing `history.sqlite` and drafts. Use a
dedicated location with access limited to you. The database is ordinary SQLite.
The process reading the study can see its contents.

The helper needs Git and Python 3.12 with SQLite and `jsonschema`. If needed,
prepare an environment in the study directory and launch from the same shell.
Replace both paths before running these commands.

```sh
REPO="/absolute/path/to/example"
WORK="/absolute/path/to/example.architecture-study"
mkdir -m 700 -p "$WORK"
python3.12 -m venv "$WORK/venv"
. "$WORK/venv/bin/activate"
python3 -m pip install 'jsonschema>=4.18,<5'
cd "$WORK"
```

### Claude Code

With the installed Claude Code plugin, start the coordinator as the main session.

```sh
claude --agent thinking-frameworks-skills:architecture-guide
```

For [manual copies](../README.md#installation) use `claude --agent architecture-guide`.
Install the three architecture agents and five skills with their resources. Use
the registered names for your installation as in the [launch guide](orchestrator-launches.md).
Grant read access to the checkout and write access to the study directory.

> Study the Git repository at /absolute/path/to/example on main. Start at
> the earliest traceable feature. Use the cartographer and have the reviewer
> challenge its most important rule. Save M0 in this private directory.
> Show one diagram and a supported interface comment, or the missing test. Stop before M1.

### Codex

Use the [native TOML roles](../.codex/agents/) in the main conversation's
workspace. To try only this workflow, start in the new private study directory
above and point `LIBRARY` at a checkout of this library. Skip the skill copy
if the same five methods are already enabled. Avoid duplicate definitions.
This example uses a new directory so it leaves personal settings alone.

```sh
LIBRARY="/absolute/path/to/claude"
mkdir -p .codex/agents .agents/skills
cp "$LIBRARY"/.codex/agents/architecture-*.toml .codex/agents/
cp -R "$LIBRARY"/skills/architecture-* .agents/skills/
```

Start a fresh local Codex session there. Check that the roles and skills are
available. See the [Codex setup](codex-agents.md) for user-level installation
and the optional coach and design critic. Try this in the main chat.

> $architecture-study Study /absolute/path/to/example on main. Delegate
> the plan to architecture-guide. Use architecture-cartographer to map
> the first working feature and architecture-reviewer to challenge one rule.
> Save M0 here, show the verified evidence and stop before M1.

In either host, use “Explain in chat only. Do not save a study” for a
walkthrough without files.

## Which skill runs when

| Question | Method | Required input |
|---|---|---|
| How should we learn this project? | [architecture-study](../skills/architecture-study/SKILL.md) | Goal, checkout and scope. The main conversation coordinates. |
| What existed at this point? | [architecture-history](../skills/architecture-history/SKILL.md) | Branch or milestone and permission for any save |
| What can a caller rely on? | [architecture-contracts](../skills/architecture-contracts/SKILL.md) | Pinned code and test evidence or a named gap |
| Who owns this rule? | [architecture-views](../skills/architecture-views/SKILL.md) | Saved ID and desired scope or rule |
| Would removing the wrapper simplify a change? | [architecture-redesign](../skills/architecture-redesign/SKILL.md) | Baseline rule, affected callers and a requirement to replay |

A single lookup uses the relevant method directly. Delegate a substantial
mapping task or an independent challenge. Review waits for the claim it
depends on. When comparing separate claims, check every returned ID and
revision before combining answers.

## Permissions and handoffs

**Claude Code** uses Markdown agents with YAML frontmatter. The main guide
preloads the study method and uses `Skill` for other methods on demand.
Only the main session uses the worker allowlist. A delegated guide returns
a plan. Both dedicated specialists preload contracts and list only `Read`.
That tool permits reading accessible files. Restrict the workspace separately
when stronger isolation is needed. The guide's Bash access can also write
files, so keep normal host permissions in effect. The shared skills have
no `allowed-tools` grants, automatic shell commands or fork directives.
See the [subagent fields](https://code.claude.com/docs/en/sub-agents#frontmatter-reference)
and [skill permissions](https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill).

**Codex** uses the main chat as sole writer and dispatcher. The three native
advisors disable shell, apps, memories and the permission-request tool.
The parent loads enabled skill text and includes the relevant method with
the assignment. It supplies planning rules to the guide, contract rules to
the two specialists and the snapshot field guide to the cartographer.
A missing method blocks the corresponding step. The parent controls the
sandbox, approvals and MCP access. See [custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema)
and [skill loading](https://learn.chatgpt.com/docs/build-skills).

## Who does what

| Need | Owner | Output |
|---|---|---|
| Set the cutoff and resume | [architecture-guide](../agents/architecture-guide.md) or coordinating parent | Last verified ID, pinned commit, scope and next question |
| Map one workflow | [architecture-cartographer](../agents/architecture-cartographer.md) | Candidate snapshot and precise evidence gaps |
| Challenge a consequential claim | [architecture-reviewer](../agents/architecture-reviewer.md) | Verdict, rival explanation and distinguishing test |
| Practice predicting a change | [abstraction-coach](../agents/abstraction-coach.md) | One question based on the observations so far |
| Check whether a diagram answers the question | [cognitive-design-architect](../agents/cognitive-design-architect.md) | A critique of the selected view and a way to check comprehension |

Only the coordinator records a snapshot. Send specialists the minimum authorized
material, with original paths and line numbers at the selected commit. Omit the
first author's verdict when asking for independent review. Never run old
project scripts to fill gaps. The user can supply a test run for the revision.
Record which claims come from inspection and which have execution evidence.

## Follow the history

1. Use [architecture-history](../skills/architecture-history/SKILL.md) to read
   the oldest available first-parent commits. Skip scaffolding until you can
   trace one input to an effect. Report shallow history, squashes and missing
   evidence. A milestone can span several commits.
2. Use [architecture-contracts](../skills/architecture-contracts/SKILL.md) to
   discover what callers have to know. For example, retrying a file upload might
   reuse a job because the bytes match or because the request ID matches. Find
   the test that varies one of them. If it is missing, keep both hypotheses.
3. Build a [snapshot](../skills/architecture-history/resources/snapshot.md).
   Name each decision consistently across milestones, even when code moves.
   Record the promise, the caller's obligation, the hidden detail and each
   component's role. Cite the test setup and assertion. Leave the historical
   reason unknown without a contemporary source.
4. For a requested save, pass `--expect ID FULL_COMMIT` to both `check` and
   `record` using the original assignment. Recall the ID using the [command reference](../skills/architecture-history/resources/memory.md).
   The helper checks the graph, commit and line ranges. A human or reviewer
   must still check whether the evidence supports the claim.
5. Advance to the next meaningful requirement. Recheck earlier claims at
   that commit. Separate a contract change from a new owner or a file move.
   Keep each snapshot complete for the chosen scope. At the tip, reconcile it
   with the committed tree and flag anything outside the studied workflow.

## Ask a second question

- **Resume** — “Read the last saved milestone and notes. Advance one change.
  Show which callers had to learn something new and cite the test.”
- **Practice** — “Use only M0 and the new requirement. Ask me to predict
  what changes and wait.” For a blind exercise use a fresh context with only
  that material. The tool cannot erase future facts from a conversation.
- **Compare** — “Show M1's responsibility matrix. For any two components
  deciding the same rule, check whether their behavior should differ.”
- **Redesign** — “Compare the current boundary with removing the wrapper and
  moving the decision behind one interface. Replay the earlier requirement,
  identify a possible regression and save a proposal. Leave source unchanged.”

Use [architecture-views](../skills/architecture-views/SKILL.md) to choose
the smallest useful view. Start with the question and data, then check that a
reader can answer it, following [Munzner's nested model](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/).
Use [C4](https://c4model.com/diagrams) context for neighbors, containers for
runtime boundaries and components for one application. For a rule that crosses
boundaries, use the matrix. A numbered scenario illustrates a route. Follow
a symbol and its test for the code-level explanation.

## What persists

Each milestone is a versioned JSON graph stored in SQLite. Elements, links,
rules, scenarios and evidence have stable IDs. A rule can cross components.
A note records both the milestone it concerns and the one at which it became
known. Predictions, reviews, later interpretations and proposals remain
separate from snapshots. Corrections append a new milestone at the same commit.

For direct access, set `H` to the installed `architecture-history/resources/history.py`.
These examples use the IDs from the sample snapshot. Use the actual IDs from
your own study.

```sh
DB="$WORK/history.sqlite"
python3 -B "$H" --repo "$REPO" --db "$DB" recall M0
python3 -B "$H" --repo "$REPO" --db "$DB" notes --at M0
python3 -B "$H" --repo "$REPO" --db "$DB" view M0 containers imports
python3 -B "$H" --repo "$REPO" --db "$DB" packet M0 import.identity
```

The last command returns one rule, its participants, related scenarios and
cited Git excerpts as JSON. An agent can trace a diagram ID back to the code
without interpreting pixels. Append `--review` for a narrower packet of claim,
obligation and primary evidence that omits the author's verdict. Keep
derived Markdown, Mermaid and exported code
private. A local CLI lets either host use the same checks without an MCP server.
The host's permissions still control access to files, tools and model context.

If a save times out, recall the same ID before retrying. If another writer has
advanced the database, reload the head and reconcile the draft. A divergent
branch needs its own study. Keep the original Git objects and checkout path
available for excerpt retrieval. Back up the database while idle. For a
maintainer walkthrough, see the [acceptance scenarios](../tests/scenarios/architecture-guide.md).
