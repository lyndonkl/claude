# Commands and storage

Set `H` to the absolute path of [history.py](history.py) in this installed skill. `REPO` is the checkout root. `WORK` is the absolute path of a dedicated private directory for this study, for example a sibling of the checkout. Use a separate database for each checkout and line of history. If a location is already configured, honor it. Keep databases, exported code and draft files out of shared source control.

Set `COMMIT` to the full SHA chosen for the assignment before accepting a draft. Pass that independent value and ID to both `check` and `record`. A matching commit elsewhere on the branch cannot substitute for the requested cutoff.

Use Python 3.12 with jsonschema 4.18 through 4.x and Git. If unavailable, report what is missing and continue an explicitly unsaved analysis if useful. No MCP service or remote credentials are required.

```sh
DB="$WORK/history.sqlite"
python3 -B "$H" --repo "$REPO" timeline --tip HEAD --limit 20
python3 -B "$H" --repo "$REPO" --db "$DB" check "$WORK/M0.json" --expect M0 "$COMMIT"
python3 -B "$H" --repo "$REPO" --db "$DB" record "$WORK/M0.json" --expect M0 "$COMMIT"
python3 -B "$H" --repo "$REPO" --db "$DB" status
python3 -B "$H" --repo "$REPO" --db "$DB" recall M0
python3 -B "$H" --repo "$REPO" --db "$DB" recall M0 --excerpts
```

Use `timeline --after FULL_COMMIT` to continue. Use the same `--tip REF` on timeline, check and record if following a different branch. A cursor outside that first-parent path fails. Keep future subjects and patches out of coaching. The first record initializes SQLite. Check is read-only. Recall reads one snapshot with no notes. Excerpts additionally resolve the cited line ranges in the original Git objects. They can contain sensitive text. Retrieve only authorized material. Protect the original Git history as well as the database.

```sh
python3 -B "$H" --repo "$REPO" --db "$DB" note guess1 --about M0 --at M0 --kind prediction --body "Only the importer needs to change."
python3 -B "$H" --repo "$REPO" --db "$DB" notes --at M0
```

A note ID is unique. `--at` must be the current saved head on a new write. `--about` can identify an earlier milestone. Notes have four kinds, prediction, review, interpretation and proposal. A later interpretation about M0 stays out of the M0 notes query. Keep answers to upcoming exercises out of notes until the reveal. For coaching, pass the selected snapshot and requirement alone. Restrict access through the host. SQLite stores the records in plaintext.

A writer holds one SQLite transaction. A new ID must name the current head as `previous`. Resubmitting identical data returns the existing receipt. Reusing an ID with conflicting content fails. Correct errors by appending a new ID with the same Git commit, revising affected claims and explaining the correction. Never rewrite earlier records. A failed or ambiguous write requires a readback. If the repository moves, restore the original checkout path or start a separate study. Back up the database when no writer is active. Keep an explicit account of any unavailable revisions.
