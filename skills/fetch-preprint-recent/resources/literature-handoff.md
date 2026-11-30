# Literature search handoff, version 1

The fetch skills return one **source envelope** each. The search worker converts
those envelopes into one **search result**, dedupes within the query, and returns
that JSON document directly. The caller owns cross-query dedupe and all files.

## Source envelopes → search result

Each fetch envelope retains `server`, `window`, its counts, and `records`. Add:

- `status`: `complete` when the requested retrieval/filtering finished, `partial`
  when pages/abstract requests failed, a cap was reached, or invalid rows were
  dropped, and `failed` when no usable retrieval was possible.
- `warnings` and `fetch_errors`: arrays of objects with `code`, `message`, and
  optional `record_id` or `cursor`. Never append diagnostics outside JSON.

For each envelope, the search worker:

1. Reads its `records` array, not the envelope as a paper. Records still use
   `server` at this boundary. Map that field to `source` and remove `server` from
   the normalized paper. A record's server must match the enclosing envelope;
   conflicting identities are dropped with `dropped_record` and partial coverage.
2. Preserves IDs, DOI spelling, URLs, author order, dates, and optional metadata
   such as PMID/PMC IDs, PDF URLs, categories, and versions. Do not turn titles
   into abstracts or invent dates. Missing, empty, or whitespace-only abstracts
   become `abstract: null` plus a `missing_abstract` warning; keep title matches.
   Other invalid required fields produce a dropped-record warning and mark that
   source partial. Empty author lists may be kept with `missing_authors`; do not
   apply author-based dedupe when the first author is unknown.
3. Copies source warnings into result `warnings`, and source `fetch_errors` into
   result `errors`, attaching `source` to each diagnostic. Include useful cursor
   details in the message. Retain cap/failure notices even if dedupe removes all
   that source's primary records.
4. Applies the worker's within-query dedupe rules. `also_versions` entries use
   `{source, url}` too. Do not replace a missing abstract with a different version's
   text without provenance; keeping null is valid.
5. Returns exactly one JSON object matching
   [the search-result schema](literature-search-result.schema.json), with no code
   fence, commentary, or trailing warnings block. The caller must parse the whole
   response and inspect status before handing `records` to extraction.

## Search status

`sources` contains all four names: `biorxiv`, `medrxiv`, `pubmed`, and `arxiv`.

| Search status | Meaning and caller action |
|---|---|
| `complete` | All four sources completed. An empty `records` array is a valid zero-result search, not an error. Missing-abstract warnings may still exist. |
| `partial` | At least one source is partial or one/two sources failed. Keep usable records and show the coverage gaps. Empty results do not prove that no papers exist. |
| `failed` | Three/four sources failed. Preserve any records for diagnosis, but stop automatic downstream processing and report the source failures. |
| `invalid_input` | No fetches attempted; all sources are `not_attempted`, records is empty, and errors names the invalid input. |

For valid requests, every source is attempted; use `failed` with a concrete error
when a required capability/transport is unavailable. A source returning zero
matches after successful retrieval is `complete`. A missing abstract field alone
is a warning; a failed abstract request is a retrieval error and partial coverage.
`complete` describes retrieval coverage, not scientific quality or full-text access.

The JSON Schema checks shape and aggregate status consistency. It does not prove
that network requests ran, dedupe was correct, diagnostics reflect every failure,
or the returned papers actually match the request. Those require trace review.

## Extraction and persistence

The caller passes **one normalized `records` item** as `paper_record`, never the
whole search envelope. `abstract: null` is valid input; the extractor must expose
the missing evidence rather than silently discard the paper or invent content.
Synthesis consumes extraction files, not raw search envelopes. Source-level
warnings remain in the caller's run record and are disclosed with any digest.

Search workers write no files or caches. A skill is instructions, not a hidden
cache-writing process. A file-capable caller may save the normalized result as a
search snapshot. Raw API caching is separate and optional: the caller must have
the actual raw responses and an explicitly assigned cache directory, and key
entries by source, full date window, query/categories, and page. Never label
normalized records as raw API data or invent a cache hit. Extraction PDF caches
belong to the extractor and are unrelated to these search-response snapshots.
