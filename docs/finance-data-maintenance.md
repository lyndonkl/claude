# Finance fixtures and analysis inputs

Bundled worked examples, reference tables, and `knowledge/` notes preserve the
historical sources used to build these methods. Passing selftests establishes
agreement with those cases; it does not make their market inputs current.

## Keep two kinds of data separate

| Data | Owner/location | Maintenance rule |
|---|---|---|
| Historical examples and expected results | Versioned skill resources | Preserve the stated source/vintage; corrections need a reviewed provenance explanation |
| Reference tables shipped with the plugin | Versioned `resources/data/` files | Treat as historical defaults with explicit `as_of`; do not refresh in place during a user's analysis |
| Inputs for a particular valuation | Caller-owned analysis workspace | Record valuation date, retrieval date, source, units/currency, transformations, and applicable vintage |
| Refreshed table snapshots | Caller-owned input directory | Retain original download and normalized copy; pass supported override paths explicitly |

A plugin update must not silently replace the inputs of an existing analysis.
Store the exact inputs and commands with its output so it can be reproduced.
Keep private/company-specific inputs outside this public repository.

## Refresh procedure for an analysis

1. Read the mandate's valuation date and the workflow's existing freshness and
   consistency gates. Inspect each required table's actual `as_of` and source;
   an install date or download date is not its observation date.
2. When a refresh is required, fetch the applicable source into the analysis
   workspace. Record source URL/document, retrieval time, publisher vintage,
   checksum, units/currency, and any normalization. Retain the raw source.
3. Validate the normalized file's schema and required fields. Check units,
   missing values, keys, and vintage compatibility before calling the calculator.
   A missing value remains missing; do not coerce it to zero.
4. Pass the supported override explicitly. For example, `reference_data.py`
   lookups accept `data_dir`; applicable cost-of-capital operations accept
   `ratings_path` or `probabilities_path`. Check the chosen subcommand's current
   `--example` and instructions; there is no universal override flag for every
   engine. Never assume a new file is used merely because it is nearby.
5. Record the actual command/payload, selected input paths, vintage checks, and
   output. If current inputs cannot be obtained or fail a required gate, return
   the missing-input/stale status specified by that workflow. Disclose any
   expressly permitted historical fallback; do not report it as current data or
   bypass a blocking gate.

The existing [data requirements](../knowledge/frameworks/data-requirements.md)
and each calculator's input contract govern field-specific freshness rules.
This maintenance guide does not change the financial methodology or refresh
cadence. A retrieval failure does not justify altering expected test values.

## Changing a bundled historical fixture

Use a separate PR that identifies the affected source, old and proposed vintage,
reason for the correction, and impact on expected results. Preserve the previous
case when it represents a valid historical example; add a separately named case
for a new vintage. An algorithm fix and a changed fixture should be reviewable
independently. Re-run the relevant deterministic selftests and explain any
changed result from evidence, rather than changing expectations to match code.

No financial data was refreshed as part of the repository cleanup. No current
market accuracy or live valuation acceptance is implied by static validation.
