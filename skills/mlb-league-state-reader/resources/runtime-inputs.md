# MLB runtime inputs

Use this contract for direct skill calls as well as agent-led runs. Instructions
and examples do not supply a user's league, private workspace, or Yahoo access.

## Contents

- [Workspace and handoffs](#workspace-and-handoffs)
- [Identity and sources](#identity-and-sources)
- [Factual snapshot compatibility](#factual-snapshot-compatibility)
- [Rules](#rules)

## Workspace and handoffs

Require a caller-supplied `workspace_root` and resolved task paths, or the plain
workspace manifest described in [MLB onboarding](../../../docs/mlb-workspace.md).
Resolve a manifest's relative root from its containing directory, then resolve
its `paths` values from that root. A mapping replaces the conventional path.
`yahoo-mlb/`, `context/`, `signals/`, and `tracker/` in these skills and resources
refer to that selected external workspace, never this installed plugin. Resolve
skill resources from the installed skill directory instead.

Read only the task-required config, profile, frameworks, and dated source inputs.
Pass their resolved paths, `as_of`, and the same rules/identity to downstream
methods. Preserve single-variant output restrictions: a method does not grant
permission to edit shared logs or profiles. Missing inputs return the specific
field/path and blocked operation; do not create replacement frameworks or guess
an existing private project. Unaffected work may continue with its limits stated.

## Identity and sources

Read `league_id`, the user's `team_id`, `season`, `timezone`, and `as_of` from the
supplied config. Use the verified team catalog to resolve opponent IDs; exclude
the user's ID when profiling all opponents. Do not assume IDs are consecutive,
that there are 12 teams, or that a familiar team name identifies the user.

The URL placeholders `{league_id}`, `{team_id}`, `{opponent_team_id}`, and
`{week}` must be resolved from those inputs before navigation. The `/b1/` URL
patterns in these resources are examples of Yahoo routes; prefer the current
season's verified URLs supplied in the data-source config. Validate the league,
season, and team on returned pages or exports. A mismatch blocks that source;
never fall back to the maintainer's league or another season.

Authenticated Yahoo tools must actually be available and permitted; this file
does not add browser or tool permissions. Prefer a supplied current export/paste
when requested. Otherwise use the configured connection if available, or return
the exact requested page/export to the caller. Public WebFetch/search is not
authenticated private league state. Delegated workers return pending questions;
they cannot assume an answer, login, or new authorization.

Record source time, actual consulted URLs (or export path), source mode, and
missing fields. Never claim a successful fetch from a URL template. Keep unknown
availability distinct from an observed empty free-agent pool. Reuse a compatible
fresh league-state handoff; a stale, mismatched, or incomplete signal needs its
missing inputs refreshed, not blind reuse solely because its filename is today.

## Factual snapshot compatibility

`league-state` and `opponent_profile_summary` are factual snapshots, not invented
advocate/critic runs. Before persistence, read the caller's signal framework and
confirm it defines the exact type, body fields, provenance, and filename. The
bundled score-signal enum/template is not a replacement for that external schema.
For these snapshots, validate ordinary roster, ledger, and profile fields with
that schema; apply score ranges only to fields actually declared as scores.
Require variant metadata only if variants actually ran and the schema calls for
it. A factual snapshot may use its schema's canonical filename without a variant
suffix. If this type or naming contract is absent, return `needs_schema` with the
inline payload and exact missing contract; do not invent a framework, alias the
type, manufacture variants, or bypass the emitter by writing directly.

Record `source_urls` only for URLs actually consulted. For export/paste inputs,
retain a source record with mode, supplied path or message identifier, source
as-of time, and the fields it supports. If no web page was used, do not invent a
URL to satisfy validation. Persist export-only snapshots only when the supplied
framework explicitly supports that provenance shape (including an empty URL
list); otherwise return `needs_schema` and the inline snapshot. The same gate
applies to derived signals whose only sources are these snapshots. Failed URL
attempts are diagnostics, not evidence for populated facts. If every source
failed and no usable export exists, return `needs_input`; do not persist an
empty success signal or overwrite the last valid profile.

All scheduler/calendar payloads also require schema support for their exact type
and filename; the historical `playoff.md` name is not an automatic alias for
`type: playoff-push`. Before activation, null
playoff fields mean not computed, not numeric zero. A `playoff-push` stub or trade
with null `playoff_impact` must use a supplied schema that permits those fields,
config-derived provenance, and the actual filename. Otherwise return the dated
stub inline with `needs_schema`; do not invent a URL, variant, score, or alternate
type merely to persist it.

## Rules

Current supplied rules govern roster slots, scoring, budgets, week boundaries,
locks, transactions, and calendar dates. Read the required fields before the
affected method. These methods were authored for OBP/QS H2H categories; if a
method's assumptions do not fit the supplied format, return the incompatibility
instead of pretending to support it. Names, IDs, budgets, dates, and player facts
in worked examples are historical illustrations, never runtime defaults.

For the affected operation, resolve these values from the supplied config or its
documented mapping (not from a date or an example roster):

- League state: `league_size`, ordered `roster_slots`, `cat_list`,
  `cat_inverse_list`, `cat_win_threshold`, `tie_rule`, minimum-IP/PA rules,
  `current_week` with its dated scoring-period start/end, and lineup-lock policy.
- FAAB: `faab_budget` (initial allocation), current `faab_remaining`, dated
  winning bids and signed credits/adjustments, `minimum_bid`, `bid_increment`,
  `zero_bids_allowed`, and waiver tiebreak rules. Reconcile
  `remaining = initial + credits - debits - winning_bids`; never use $100 as the
  initial allocation or infer spending solely from a balance when adjustments
  are possible. A missing/incomplete ledger means spending is unknown; a dated
  observed balance can still be reported with its source and limitations.
- Bid policy: `faab_conservation_until` (date or explicit `none`), a supplied
  season-pace policy/multiplier, and any explicit dollar caps (including the
  handcuff ceiling when closer bids are requested). Legacy dollar
  bands in the methods are illustrative $100-budget heuristics, not current
  recommendations. Recompute through `mlb-faab-sizer` with actual units and
  rules. Unknown valuation units block a bid; do not reinterpret a 0–100 score
  as dollars. Round bids to the configured increment without exceeding balance
  or the computed ceiling; if no legal affordable bid exists, return PASS.
- Playoffs: `playoff_planning_start`, ordered `playoff_weeks` with each `week`,
  `start`, and `end`, plus `trades_enabled` and `trade_deadline` if enabled.
  A trade method using a late-season weight change also needs
  `playoff_trade_weight_from` (date or explicit `none`). Missing policy is a
  blocker, not an implicit July 1/15 boundary. Pre-gate stubs carry null values,
  a reason, and the actual activation date; a missing gate is not a valid stub.

Require valid dates, compatible scoring, positive whole-dollar bid increments for the current auction methods, nonnegative
balances, and unambiguous nonoverlapping playoff windows before the dependent
step. Different roster counts, budgets, IDs, and valid calendars are inputs;
unsupported scoring or transaction rules must be returned as incompatibilities.
