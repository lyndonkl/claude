# Conference discovery descriptions

This change shortens six conference agent descriptions after their execution
contracts are corrected. Detailed procedures remain in the agent bodies; tools
and preloads are unchanged. The before/after comparison against the execution
parent changes only the description scalars and this measurement note.

| Agent | Before characters | After characters |
|---|---:|---:|
| conf-director | 881 | 300 |
| conf-enrichment-researcher | 732 | 318 |
| conf-preference-elicitor | 897 | 296 |
| conf-program-ingestor | 758 | 295 |
| conf-schedule-optimizer | 866 | 347 |
| conf-theme-cartographer | 810 | 333 |
| **Total** | **4944** | **1889** |

Reduction: **3055 Unicode characters (61.8%)**
in these descriptions. This is not a token count or a claim about total runtime
context. Other cleanup changes add necessary workspace instructions, so the
overall batch is not claimed to shrink. Claude recommends concise descriptions
for [agent discovery](https://code.claude.com/docs/en/sub-agents).

## Routing acceptance still required

Run these model-based cases in both claimed installation modes. Record the
selected agent and any ambiguity; metadata validation does not exercise routing.

- Full conference plan or resuming multiple stages → director.
- Parse an updated program → ingestor; it must not be replaced by the scheduler.
- Research one thin abstract/speaker → enrichment researcher; a rich abstract
  should be gated out rather than expanded.
- Group talks into themes and outliers → cartographer, not preference elicitor.
- Choose between concrete sessions or revise interests → preference elicitor,
  with main-session interaction or a parent handoff.
- Optimize an already-profiled schedule or resolve overlaps → optimizer; missing
  weights remain a caller decision, not an invented preference.
- An unrelated writing or finance task → no forced conference-pipeline routing.

Live routing is unrun because model access is unavailable. Review the preserved
triggers and boundaries before accepting this reduction; retain it as a separate
PR so it can be declined without losing execution fixes.
