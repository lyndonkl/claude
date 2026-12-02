# Configure an MLB workspace

The plugin supplies agents and methods, not a Yahoo account, private league
export, or the external `yahoo-mlb` project. Provide an explicit project root or
adapt the [manifest example](../examples/workspaces/mlb.example.json), replace
`as_of`, and pass the manifest path with the task. It is a plain task input,
not a Claude settings file. Relative roots resolve from the manifest directory;
`paths` entries resolve from that root. Legacy `yahoo-mlb/` references mean this
root. A mapped path replaces the corresponding conventional file/folder.

Supply these inputs for a full coaching run:

| Input | Minimum content |
|---|---|
| `CLAUDE.md` | Operating rules, data freshness, write/approval boundaries |
| League config | Actual league/team IDs, season/timezone, scoring categories and inverse categories, roster/lineup locks, FAAB/trade limits, playoff weeks/deadlines, reseeding/tie rules |
| Team profile | Dated roster, positions, injuries, FAAB remaining, standings, current matchup |
| Frameworks | Signal/log formats, variant priors, game-theory rules, data sources, category/FAAB definitions, beginner glossary |
| Opponents | Dated matchup profile and the observations supporting it |
| Availability | Current league-specific free agents; national ownership is not proof of availability |
| Tracker | Existing decision/variant history when calibration is requested; no history means no inferred prior performance |

The repository's MLB methods target H2H categories. A different scoring format
requires an explicit compatible method, not silent reinterpretation. Historical
12-team, roster-size, $100 FAAB, week-21–23 and August/September date examples do
not establish your league's current settings. Supply those settings before using
the affected method; incompatible rules produce a blocked-step explanation.

## Identity and season-calendar fields

The dated league config supplies `as_of`, `season`, `league_id`, `team_id`, and
any owner/team display names. A missing display name does not justify substituting
the maintainer's identity. The [fictional calendar example](../examples/workspaces/mlb-league-config.example.json)
shows different dates/week IDs; it is a calendar-focused fixture, not real Yahoo
rules or a complete analysis input. To use that file layout, copy/adapt it as
`context/league-config.json`, matching the manifest's `paths.league_config`.
Replace example identities and dates with your actual supplied information.

Playoff scheduling requires `playoff_planning_start`, ordered `playoff_weeks`
entries with `week`/`start`/`end`, `trades_enabled`, and `trade_deadline` when trades
are enabled. An explicit `trade_deadline: "none"` is allowed only when supported
by the supplied league rules. Trade impact weighting also requires `playoff_trade_weight_from` (date or explicit `none`); the historical July 15 change is not a default. Current-week filenames need a dated `current_week`
or a complete league calendar; agents must not assume the fantasy season starts
in MLB week 3. Invalid/missing fields block the affected stage by field name.
The coach and trade/streaming specialists use this same activation/window.

Standalone MLB skills use the [shared runtime input contract](../skills/mlb-league-state-reader/resources/runtime-inputs.md). Supply actual roster slots, scoring/tie/minimum rules, dated period/lock policy, and FAAB initial allocation, balance, ledger adjustments, legal minimum/increment/zero-bid rules. Dollar valuations must state their units; a 0–100 score is not a dollar bid.

Date-dependent waiver conservation requires `faab_conservation_until` and the
actual budget/balance. An explicit `none` means the owner chose no early-season
cutoff; otherwise the existing 40% approval and 60% slate-conservation gates use
that supplied date. Missing policy does not imply a July default or approval.
Historical audit dates remain provenance only, not required current snapshots.

For a minimal synthetic onboarding exercise, create a scratch config naming a
fictional team and an H2H-category format, plus a dated fictional roster. Omit the
variant catalog deliberately. Request a morning brief using the supplied root.
The expected output is a concrete missing-input report, not player advice, a
fabricated opponent profile, or an auto-created private framework. A full analysis
requires the task-specific frameworks and credible input data listed above; the
manifest alone is not a complete operational fixture.

The coach owns shared logs and synthesized signals. Its single-variant workers
receive absolute `input_paths`, distinct `output_path`, matching `as_of`, and
one explicit perspective under the [existing contract](../agents/mlb-lineup-optimizer.md#single-variant-contract).
Path mappings do not authorize extra writes. Each [worker definition](../agents/)
specifies its simulation and skill dependencies. No agent submits Yahoo transactions.

## Manual onboarding acceptance

- Move the scratch project to a directory with spaces and pass the manifest.
  Reads resolve there, without an assumed sibling `yahoo-mlb` checkout.
- Omit the roster or variant catalog: receive resolved missing paths and the
  blocked stages, without guessed IDs, FAAB, availability, or priors.
- With the fictional calendar, `as_of: 2030-06-12` defers until June 15;
  `as_of: 2030-06-16` activates planning for weeks 20–22 and the July 31 deadline.
  Replace the missing task-specific frameworks as needed for a complete run.
  No July 1/2026 gate, weeks 21–23, or August 6 deadline may leak into output.
- Remove `playoff_planning_start` or one playoff date range: expect a blocker
  naming that exact field, with no guessed calendar or completed score.
- With no authenticated Yahoo tool, the coach requests a current export/paste
  rather than treating public search results as private league state.

These scenarios await live model execution. Repository checks validate links
and configuration; they do not establish current data accuracy or Yahoo access.
