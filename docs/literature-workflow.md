# Running the literature workflow

Use the main conversation in Claude Code or local Codex to coordinate three
workers. Claude uses [Markdown definitions](../agents) with skill preloads.
Codex uses [native TOML definitions](../.codex/agents) and inherits the enabled
skills. [Install the roles separately](codex-agents.md#installation) for Codex.
The project supplies orchestration, choices and output paths.

| Stage | Worker | Result |
|---|---|---|
| Search one query/window | `literature-scan-coach` | One JSON envelope with records and source diagnostics |
| Extract one paper at one pass depth | `paper-extractor` | Path to a Markdown extraction with status frontmatter |
| Summarize one extraction | `paper-synthesizer`, mode `a` | Path to a per-paper summary |
| Cluster kept summaries and write a digest | `paper-synthesizer`, mode `b` | Digest path; also writes the papers list and summary context lines |

Delegate independent tasks to registered roles and wait for verified results.
In Codex, use the bare role names and load enabled methods on demand. In Claude
Code, use the Agent tool. For Claude plugin installation, worker names have the `thinking-frameworks-skills:`
prefix, such as `thinking-frameworks-skills:paper-extractor`. Manual installations
use bare names. Select the registered name shown by Claude; an announcement or
an @-mention alone is not evidence that work completed. If a worker/tool is
missing, report the blocked stage instead of simulating its result.

Claude's [subagent documentation](https://code.claude.com/docs/en/sub-agents)
defines `tools` and skill preloading. The workers apply their preloaded methods
themselves; they do not call each skill as an independent agent. The search worker
has Read, Bash, and WebFetch for bundled resources, request pacing, in-memory
processing, and fetching. Its no-file-write rule is an instruction, not a Bash
sandbox. It uses PubMed's E-utilities fallback because its tool list does not
grant PubMed MCP access. Extraction additionally needs `curl` for PDF downloads.

## Parent responsibilities and call order

1. **Prepare the run.** Resolve the date window (at most 31 inclusive days per
   search call), queries, arXiv categories or null, ISO week tag, watchlist,
   relevance criteria, prior kept IDs/titles, maximum kept count, and synthesis
   style with the user. Create explicit input/output locations in the literature
   workspace. Give every worker paths that resolve in its working directory;
   do not rely on another agent's unstated project defaults.
2. **Search.** Call the coach once per query with `window_from`, `window_to`,
   `query`, and `arxiv_categories`. Use a literal phrase or the coach's supported
   OR syntax; it normalizes the terms once for all four sources. Arbitrary Boolean
   or provider-specific expressions return `invalid_input`. Parse the entire response using the
   [v1 handoff contract](../skills/fetch-preprint-recent/resources/literature-handoff.md).
   Save each envelope, including diagnostics, in the parent's run record.
   `complete` with no records is a valid empty result. `partial` requires a
   visible coverage note; `failed` or `invalid_input` stops automatic downstream
   processing. Dedupe the union across queries using the coach's identity rules.
3. **Extract.** For each candidate, pass one normalized `records` item as
   `paper_record`, plus `pass`, `output_root`, and `week_tag`. Begin with Pass 1;
   request Pass 2 only after the following selection step. Read the returned file
   and verify `paper_id`, `passes_completed`, and `full_text_available` before
   continuing. Pass 3 requires an explicit user request. Parallelize different
   papers if useful, but run passes for the same paper sequentially.
4. **Filter in the parent.** Load and apply
   [paper-relevance-filter](../skills/paper-relevance-filter/SKILL.md) to normalized
   `papers`, verified Pass 1 `extractions` keyed by ID, `watchlist`, `criteria`,
   `prior_ids`, `prior_records`, and `max_kept`. Resolve REVIEW decisions with the user or an
   explicitly agreed policy. Do not silently treat unresolved REVIEW as KEEP or
   DROP. Persist decisions/rationales, and prepare a dropped-records JSON array
   with `id`, `title`, `first_author`, and `reason` (use `[]` when none dropped).
5. **Synthesize Mode A.** For each KEEP paper with completed Pass 2, pass `mode=a`,
   `extraction_path`, `output_path`, `topic_path`, and `style_path`. Write to a fresh, run-specific summary directory. Verify its
   exact membership and every completed file before Mode B.
   Full-text failure is allowed only with the extraction's evidence limitations
   retained in the summary. Metadata-only notes cannot justify scientific claims.
6. **Synthesize Mode B.** After all selected Mode A calls finish, pass `mode=b`,
   `per_paper_summary_dir` (completed KEEP summaries only), `digest_path`,
   `papers_list_path`, `prior_digests_dir`, `dropped_records_path`, `topic_path`,
   `style_path`, and `append_to_recent_digests=false`. Pass the verified historical
   digest paths, membership and coverage in the task context. A completed search
   can yield zero KEEPs. Failed coverage cannot. For README updates, set the
   flag to true and include an explicit `readme_path`.
7. **Verify and present.** Read the digest and papers list, reconcile counts and
   IDs with the parent's decisions, and show search coverage gaps alongside the
   digest. Search diagnostics remain in the run record even when dedupe or
   relevance filtering removes a paper. The parent owns any publication step.

## Example request to the main session

Adapt the window, topic, criteria, and paths to your project. This is a request
for the parent to coordinate the workflow, not a new slash command:

```text
Coordinate the literature workers for 2026-11-22 through 2026-11-28,
query "protein language model", arxiv_categories=["cs.LG", "q-bio.BM"],
week_tag=2026-W48. Read my watchlist, relevance criteria, and digest style
from the paths I provide; ask for anything missing before starting.
Use output_root=runs/2026-W48/extractions and keep all other outputs
under runs/2026-W48. Search with literature-scan-coach, validate its
JSON envelope, extract Pass 1, and apply paper-relevance-filter
in this main session. Resolve REVIEW papers with me. Request Pass 2 for
KEEP papers. Run paper-synthesizer
Mode A for KEEP papers, then Mode B for their completed summaries only.
Set append_to_recent_digests=false. Read the resulting files before
presenting the digest, and report missing-source or evidence limitations.
```

## Acceptance checks and limits

Offline checks from the repository root:

```sh
python -m pip install -r scripts/requirements-validation.txt
python -m unittest discover -s tests -v
python scripts/validate_repository.py
claude plugin validate --strict .claude-plugin/plugin.json
claude plugin validate --strict .claude-plugin/marketplace.json
```

The [synthetic fixture](../tests/fixtures/literature-handoff.json) documents source
envelopes and an expected normalized response, including duplicate versions,
missing abstracts, and a source outage. The tests validate the response schema
and reject malformed/status-inconsistent cases. They do not execute a fetcher,
normalizer, model, or network service.

When model access is available, run a bounded search and one paper through the
workflow in a scratch project. Inspect the trace for actual source requests,
rate-limit waits when needed, and zero search-worker file writes. Validate the
whole search response against the schema with date/URI format checking enabled.
Read the extraction and synthesis artifacts; verify original IDs, requested
passes, the extractor-owned PDF cache, preserved evidence limits, and a KEEP-only
digest. Repeating an already completed extraction pass must not duplicate it.
A verified empty run exercises empty synthesis, but cannot test per-paper extraction.
Record any blocked source/stage honestly. Offline passes alone do not establish
that live fetching, deduplication, tool permissions, or model behavior works.
