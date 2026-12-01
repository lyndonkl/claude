# Substack corpus and strategy operations

Librarian, Curator, and Growth Strategist execute their preloaded methods and read
the methods' supporting files. They preserve the separate ownership of corpus,
section-map, and goals. Handoffs return to a caller; no agent dispatch or schedule
is implied by naming the next role or a cadence. See Claude's
[preloading model](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents).

Supply `workspace_root` directly or in a manifest. A relative manifest root resolves
from the manifest directory. All publication paths resolve under that root unless a
matching logical path is explicitly mapped by `paths`; relative map values resolve
under the root. A map does not widen each agent's write permissions.

## Manual acceptance scenarios

Use a scratch publication and synthetic notes; never a real inbox for destructive
failure testing. Record actual reads, writes, moves, and resulting paths.

- **Librarian search:** request existing notes on a topic. Expect ranked excerpts
  with no ingestion, move, seed, state, or ledger changes.
- **Librarian ingest/retry:** ingest one note, then request the same item again.
  Expect an actual fingerprint, one coherent seed/ledger/changelog update, intact
  source moved only after verified writes, and duplicate recognition. Deny a seed
  write: expect the source to remain in the inbox and the failure to be reported,
  never a successful-ingest claim. Published/draft files stay unchanged.
- **Curator cadence:** supply a last-review date less than 28 days ago. Expect the
  documented skip/warning behavior, no clustering result presented as completed,
  and no section mutation. A scheduled run does not create a future scheduled task.
- **Curator accepted update:** provide enough dated posts and required context for
  a valid cycle. Expect a real snapshot before map changes. Deny the snapshot write:
  the map stays unchanged. A visual-identity request returns a handoff to the caller.
- **Strategist missing history:** supply fewer than three qualifying weeklies or no
  Curator review. Expect a specific prerequisite failure, not an invented rollup.
  On a complete fixture, goals changes remain proposals inside the review artifact;
  the actual goals and section-map files stay unchanged.

For interactive plugin use, launch `claude --agent thinking-frameworks-skills:librarian`
(or the selected role). Manual installations omit the namespace. Delegated workers
return unresolved questions to the caller. Static checks do not run these scenarios
or prove ingestion recovery, cadence decisions, or analysis quality.
