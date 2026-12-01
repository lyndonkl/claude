# Bundled finance selftests

Run all eleven deterministic selftest commands with Python's standard library:

```sh
python3 scripts/run_finance_selftests.py --output /absolute/scratch/finance-selftests.json
```

The runner resolves the repository from its own location, so it also works when
called by absolute path from a consumer directory. Each run copies the ten skill
directories into temporary storage, preserving sibling imports and reference
fixtures. Temporary changes and bytecode cannot modify the source fixtures.

The JSON report includes every suite, failed cases, diagnostics, and totals.
A failed check, nonzero process exit, invalid/empty report, missing script, or
timeout makes the overall command fail. `--timeout` sets a per-suite time limit
(60 seconds by default). The current baseline is 800 checks across eleven
suites; that number describes the bundled cases and is not hardcoded as a cap.

These tests exercise arithmetic and historical examples. They do not fetch
current prices, validate financial advice, demonstrate agent delegation, or
replace live workflow acceptance. Review changed expected values separately
from implementation changes; never update fixtures merely to make a run pass.
