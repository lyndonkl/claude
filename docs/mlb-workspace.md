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
Path mappings do not authorize extra writes. [Method execution](mlb-method-execution.md)
explains simulation and skill dependencies. No agent submits Yahoo transactions.

## Manual onboarding acceptance

- Move the scratch project to a directory with spaces and pass the manifest.
  Reads resolve there, without an assumed sibling `yahoo-mlb` checkout.
- Omit the roster or variant catalog: receive resolved missing paths and the
  blocked stages, without guessed IDs, FAAB, availability, or priors.
- Supply changed dates/team IDs: the handoff and output use supplied values;
  historical examples do not leak into the operational recommendation.
- With no authenticated Yahoo tool, the coach requests a current export/paste
  rather than treating public search results as private league state.

These scenarios await live model execution. Repository checks validate links
and configuration; they do not establish current data accuracy or Yahoo access.
