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

With the installed Claude Code plugin, start the coordinator as the main session.

```sh
claude --agent thinking-frameworks-skills:architecture-guide
```

For [manual copies](../README.md#installation) use `claude --agent architecture-guide`.
Install the three architecture agents and skills with their resources. Use
the registered names for your installation as in the [launch guide](orchestrator-launches.md).
Grant read access to the checkout and write access to the study directory.

> Study the Git repository at /absolute/path/to/example on main. Start at
> the earliest traceable feature. Use the cartographer and have the reviewer
> challenge its most important rule. Save M0 in this private directory.
> Show one diagram and a two-sentence interface comment. Stop before M1.

In [Codex](codex-agents.md), ask the main conversation to coordinate the
same study, delegate to `architecture-guide` for the plan and use the two
specialists for mapping and review. Keep the main conversation as the only
writer. A small question can use the skills directly. For a walkthrough
without files, specify “Explain in chat only. Do not save a study.”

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
first author's conclusion when asking for independent review. Never run old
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
4. Check, record and recall that ID using the [command reference](../skills/architecture-history/resources/memory.md).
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
python3 -B "$H" --repo "$REPO" --db "$DB" status
python3 -B "$H" --repo "$REPO" --db "$DB" recall M0
python3 -B "$H" --repo "$REPO" --db "$DB" notes --at M0
python3 -B "$H" --repo "$REPO" --db "$DB" view M0 containers imports
python3 -B "$H" --repo "$REPO" --db "$DB" packet M0 import.identity
```

The last command returns one rule, its participants, related scenarios and
cited Git excerpts as JSON. An agent can trace a diagram ID back to the code
without interpreting pixels. Keep derived Markdown, Mermaid and exported code
private. A local CLI lets either host use the same checks without an MCP server.
The host's permissions still control access to files, tools and model context.

If a save times out, recall the same ID before retrying. If another writer has
advanced the database, reload the head and reconcile the draft. A divergent
branch needs its own study. Keep the original Git objects and checkout path
available for excerpt retrieval. Back up the database while idle. For a
maintainer walkthrough, see the [acceptance scenarios](../tests/scenarios/architecture-guide.md).
