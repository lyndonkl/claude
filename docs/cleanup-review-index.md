# Cleanup batch review index

The November 30, 2026 batch, including the December 1 MIT follow-up, contains
**34 new PRs plus the existing #98**.
All are left open for maintainer review and merge; auto-merge is disabled.
This file, delivered by [#105](https://github.com/lyndonkl/claude/pull/105), is the single index for scope and merge order.
Each linked PR exposes its exact diff, current head, and live CI checks.

## 1. Review independent foundations and family fixes

These can be reviewed and merged in any order. The index PR #105 is documentation
only and can also merge at any time.

| PR | Review scope | Merge after |
|---|---|---|
| [#98](https://github.com/lyndonkl/claude/pull/98) | Scientific-writing methods, evidence, and saved drafts | Independent; targets main |
| [#99](https://github.com/lyndonkl/claude/pull/99) | Biostat methods; advisory editor stays read-only | Independent; targets main |
| [#100](https://github.com/lyndonkl/claude/pull/100) | Required/optional runtime dependencies | Independent; targets main |
| [#101](https://github.com/lyndonkl/claude/pull/101) | Design, architecture, and forecasting methods | Independent; targets main |
| [#102](https://github.com/lyndonkl/claude/pull/102) | Isolated finance selftest runner | Independent; targets main |
| [#103](https://github.com/lyndonkl/claude/pull/103) | Narrative methods and real contract validation | Independent; targets main |
| [#104](https://github.com/lyndonkl/claude/pull/104) | Substack editing, technical review, and intuition | Independent; targets main |
| [#106](https://github.com/lyndonkl/claude/pull/106) | Portable script-location convention | Independent; targets main |
| [#107](https://github.com/lyndonkl/claude/pull/107) | Substack librarian, curator, and strategy | Independent; targets main |
| [#109](https://github.com/lyndonkl/claude/pull/109) | Household methods and writer boundaries | Independent; targets main |
| [#112](https://github.com/lyndonkl/claude/pull/112) | Conference methods, enrichment, and URL ingestion | Independent; targets main |
| [#113](https://github.com/lyndonkl/claude/pull/113) | Substack signals/distribution and source retention | Independent; targets main |
| [#115](https://github.com/lyndonkl/claude/pull/115) | MLB methods and simulation capability boundaries | Independent; targets main |
| [#116](https://github.com/lyndonkl/claude/pull/116) | Sequential skill construction and operator gates | Independent; targets main |
| [#118](https://github.com/lyndonkl/claude/pull/118) | Math-coach preloads versus additional methods | Independent; targets main |
| [#119](https://github.com/lyndonkl/claude/pull/119) | Installed skills root for all finance script consumers | Independent; targets main |
| [#120](https://github.com/lyndonkl/claude/pull/120) | Historical worklists/coverage with source protection | Independent; targets main |
| [#123](https://github.com/lyndonkl/claude/pull/123) | Static context-size measurement and regression tests | Independent; targets main |
| [#124](https://github.com/lyndonkl/claude/pull/124) | World Cup methods and artifact gates | Independent; targets main |
| [#126](https://github.com/lyndonkl/claude/pull/126) | Historical finance fixtures versus current inputs | Independent; targets main |
| [#127](https://github.com/lyndonkl/claude/pull/127) | Attribution inventory; foundation for the MIT follow-up | Independent; targets main |
| [#130](https://github.com/lyndonkl/claude/pull/130) | Missing research paths and failed-save handling | Independent; targets main |

## 2. Merge dependent follow-ups after their prerequisites

| PR | Review scope | Merge after |
|---|---|---|
| [#108](https://github.com/lyndonkl/claude/pull/108) | Core finance script consumers | [#106](https://github.com/lyndonkl/claude/pull/106) |
| [#110](https://github.com/lyndonkl/claude/pull/110) | Advanced-model script consumers | [#106](https://github.com/lyndonkl/claude/pull/106) |
| [#114](https://github.com/lyndonkl/claude/pull/114) | Cross-skill finance paths | [#106](https://github.com/lyndonkl/claude/pull/106) |
| [#111](https://github.com/lyndonkl/claude/pull/111) | Biostat workspace inputs and examples | [#99](https://github.com/lyndonkl/claude/pull/99) |
| [#117](https://github.com/lyndonkl/claude/pull/117) | MLB identity, dated league rules, and workspace inputs | [#115](https://github.com/lyndonkl/claude/pull/115) |
| [#121](https://github.com/lyndonkl/claude/pull/121) | Substack corpus/configuration onboarding | [#104](https://github.com/lyndonkl/claude/pull/104), [#107](https://github.com/lyndonkl/claude/pull/107), [#113](https://github.com/lyndonkl/claude/pull/113) |
| [#122](https://github.com/lyndonkl/claude/pull/122) | Workbook extraction and source-alias protection | [#120](https://github.com/lyndonkl/claude/pull/120) |
| [#125](https://github.com/lyndonkl/claude/pull/125) | World Cup identity, edition rules, and workspace inputs | [#124](https://github.com/lyndonkl/claude/pull/124) |
| [#128](https://github.com/lyndonkl/claude/pull/128) | Run the 800 finance checks in CI | [#102](https://github.com/lyndonkl/claude/pull/102) |
| [#129](https://github.com/lyndonkl/claude/pull/129) | Conference discovery descriptions: 61.8% fewer characters | [#112](https://github.com/lyndonkl/claude/pull/112) |
| [#132](https://github.com/lyndonkl/claude/pull/132) | MIT license, plugin metadata, README, and license scope | [#127](https://github.com/lyndonkl/claude/pull/127) |

Except #121, these PRs target their parent branches so review shows only the child
change. Merge the parent first, retarget the child to main if GitHub has not done
so, and confirm the intended diff and checks before merging. #121 is additive and
already targets main, but its workspace contract should follow the three Substack
execution PRs. The three children of #106 are siblings; none depends on another.

#129 is an independently selectable context reduction. Its measured description
saving does not establish routing quality or total runtime context savings.

## 3. Review and merge the release last

**[#131](https://github.com/lyndonkl/claude/pull/131) — plugin 2.0.2 and public guide navigation.** Its review diff is three
files. All selected runtime PRs explicitly defer their version bump to this PR.

The temporary `codex/batch-integration-base` contains the proposed prerequisite
branches only to test them together. **Do not merge that aggregate branch directly
into main.** Approve and merge the focused PRs above individually.

After those prerequisites are merged, update the release branch with main if
needed, retarget #131 from `codex/batch-integration-base` to main, and verify its
small final diff and CI before merging. No force-push is required. If a prerequisite
is declined or materially changed, refresh the integration/release to match that
selection before approval. This makes the final version describe what actually ships.

## Validation and remaining decisions

- The combined proposed tree passes **36 unit tests**, **800 deterministic finance
  checks**, structural validation, and strict Claude component/manifest validation.
  The source-safety regressions include same-file/hardlink aliases and colliding
  extraction identifiers. Synthetic PDF/workbook runs also preserve source files.
- All **85 agents**, **270 skills**, and **390 preload relationships** remain.
  No historical financial fixture values were refreshed. The corrected contracts
  add text overall; no batch-wide token or context reduction is claimed.
- Live Claude routing, tool invocation, conversations, and artifact-production
  scenarios remain **unrun** because model access is unavailable. Passing static
  checks and scripted regressions does not replace those acceptance runs. Further
  preload pruning and runtime visibility tuning require that evidence.
- **The maintainer selected MIT on December 1, 2026.** #127 prepares the attribution
  inventory; #132 applies MIT to original repository material and updates the
  licensing documentation. Source-specific rights review remains open: the MIT
  choice does not establish permission for third-party material or adaptations.
- Output styles remain deferred for a later collaborative design discussion.

The original Q01–Q12 cleanup sequence is already merged. This batch covers the
subsequent family execution, external-workspace setup, runtime portability,
deterministic evaluation, measured discovery text, reconstruction tooling, data
maintenance, and attribution work. The explicit live/rights decisions above are
not represented as completed.
