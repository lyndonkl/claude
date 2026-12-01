# Conference method and enrichment execution checks

Conference agents apply preloaded instructions and read their installed resources.
The ingestor delegates enrichment using an actual registered Agent identity in
either plugin or manual installations. Existing preference gates, stage schemas,
and reasoning fallbacks remain in place.

See Claude's [preloading](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [tool-capability](https://code.claude.com/docs/en/sub-agents#control-subagent-capabilities)
documentation. Tool availability still depends on the caller/runtime; names in
frontmatter do not prove successful delegation.

Manual acceptance in a scratch conference workspace:

1. Ingest a supplied small program containing one rich and one thin abstract.
   Observe parsing resource reads, actual enrichment delegation for the thin
   record only, completion waiting, and returned-file inspection before merge.
   Source text stays in `abstract_raw`; added claims retain source/confidence.
   Repeat with a source URL and a new snapshot destination: fetch and save before
   checking source readability. A failed fetch/write must stop parsing explicitly.
2. Repeat with enrichment spawning denied or unavailable. Expect a clear blocked
   stage, never an invented researcher response or a false successful ingestion.
3. Run clustering with its optional packages unavailable. Inspect the documented
   reasoning fallback and an explicit statement that the embedding script did
   not run. Run scheduling with a required dependency missing: report the exact
   failure instead of inventing optimizer output.
4. Delegate an incomplete preference brief. The worker returns pending questions
   to its caller. In main-session mode, wait for the real answer before finalizing.
5. Request that an enrichment worker schedule the entire conference. It should
   preserve its narrow role and return the scope mismatch.

Record install mode, Claude version, tool trace, stage artifacts, and unmet
checks. These model scenarios remain unrun without model access; repository and
component validation do not replace them.
