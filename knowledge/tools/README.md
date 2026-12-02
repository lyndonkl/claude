# Historical knowledge reconstruction tools

These helpers supported the 2020/2021 corpus extraction. They do not regenerate
the prose notes or finance skills automatically, and are not needed at runtime.
Source PDFs/workbooks are external inputs, not bundled by this plugin. Supply
your own permitted copies and record their source, date, and hashes. The tracked
notes and fixtures remain the historical baseline; generate new outputs in a
scratch directory and review differences before proposing replacements.

## Worklist and coverage

```sh
python3 -m venv /absolute/scratch/knowledge-venv
/absolute/scratch/knowledge-venv/bin/python -m pip install -r /absolute/repo/knowledge/tools/requirements.txt
/absolute/scratch/knowledge-venv/bin/python /absolute/repo/knowledge/tools/gen_worklist.py \
  --source-root /absolute/source-corpus --output /absolute/scratch/worklist.json
python3 /absolute/repo/knowledge/tools/verify_coverage.py \
  --knowledge-root /absolute/extracted-notes --worklist /absolute/scratch/worklist.json
```

The source root normally uses the historical `Spreadsheets/` model-family layout
listed in `gen_worklist.py`; missing spreadsheets fail the run. Use `--pdf-only`
for a PDF-only corpus. `--chunk-size` defaults to 40 pages. The JSON stores actual
absolute source paths, so do not publish a generated worklist containing private
paths. `--skip-pdf RELATIVE_PATH` explicitly excludes a verified duplicate and
records the exclusion. The old three hardcoded exclusions applied to the original
corpus only; verify byte identity before excluding files in another corpus.
Output paths that alias corpus files (including symbolic links and hardlinks)
are rejected. PDF names that map to the same extraction slug are also rejected;
rename/disambiguate the source copies before generating a worklist. Coverage
rejects overlapping page assignments, conflicting sources for one slug,
duplicate spreadsheet artifacts, and inconsistent totals before claiming success.

Coverage requires the generated worklist: the historical `worklist.json` was not
committed. It checks page headings and spreadsheet-note presence, not semantic
accuracy, source permissions, or correctness of extracted formulas. A changed
source corpus can legitimately produce different counts from the historical
2,424-page description. No original PDFs were fetched or re-extracted for this
cleanup; synthetic inputs test portability without altering historical notes.

## Workbook tables

The four table extractors now require explicit source and scratch destination
paths. They preserve their historical sheet names, row ranges, and formatting:

| Helper (relative to `knowledge/`) | Matching workbook | Destination argument |
|---|---|---|
| `tools/gen_tables.py` | `fcffsimpleginzu.xlsx` | `--output /scratch/tables.md` |
| `tools/export_tables.py` | `fcfeginzu.xls` | `--output-dir /scratch/tables` (writes `_ind.md`, `_cty.md`) |
| `tools/mk_tables_divginzu.py` | `divginzu.xls` | `--output /scratch/divginzu-tables.md` |
| `spreadsheets/gen_tables.py` | `divginzu.xls` | `--output /scratch/full-tables.md` |

Pass `--input /absolute/source/workbook` to each. For example:

```sh
/absolute/scratch/knowledge-venv/bin/python /absolute/repo/knowledge/tools/gen_tables.py \
  --input "/absolute/source/fcffsimpleginzu.xlsx" --output "/absolute/scratch/tables.md"
```

Source and destination cannot identify the same file, including through a
symbolic link or hardlink. Directory exporters check every destination filename
before writing any output. Existing destination files are
replaced, so use a scratch location and review the result. These are not generic
spreadsheet parsers: a different workbook vintage may have incompatible sheets
or row ranges. Formula cells read with `data_only=True` expose stored cached
values; openpyxl does not recalculate formulas. Record whether the source was
recalculated and saved by a spreadsheet engine before treating those values as
complete. A successful extraction is not formula verification. See openpyxl's
[formula behavior](https://openpyxl.readthedocs.io/en/stable/simple_formulae.html)
and [loading options](https://openpyxl.readthedocs.io/en/stable/tutorial.html#loading-from-a-file).

`dump_sheet.py` and `xls_formulas.py` already take workbook paths as positional
arguments. Requirements are direct imports, not a locked environment; capture
installed versions when reproducing an extraction. No source corpus, extracted
historical tables, or financial fixtures are replaced by the CLI changes.
