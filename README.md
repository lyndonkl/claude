# Claude Code Skills Collection

![Skills](https://img.shields.io/badge/skills-283-blue) ![Agents](https://img.shields.io/badge/agents-89-blue) ![Status](https://img.shields.io/badge/status-active-brightgreen) [![Run in Smithery](https://smithery.ai/badge/skills/lyndonkl)](https://smithery.ai/skills?ns=lyndonkl&utm_source=github&utm_medium=badge)

A library of **283 skills** and **89 agents** for Claude Code, including orchestrators and specialist workers.

The same 89 roles also have native **Codex** definitions in `.codex/agents/`.
They reuse this library's skills. See [Codex installation and usage](docs/codex-agents.md)
for project/personal setup, conversational use, delegation, and runtime differences.

It covers thinking frameworks, research, writing, design, and data/ML. It covers game theory and household personal finance. Larger teams handle specific domains: a 15-agent corporate finance and valuation suite, a 10-agent FIFA World Cup fantasy backroom, a 9-agent team for growing a Substack publication, and a 9-agent studio for learning ML-driven crop genetics. Also included: five reusable primitives for gated, verifiable research pipelines, and a 3-agent narrative team that turns researched evidence into long-form nonfiction.

**Install in Claude Code:**

```
/plugin marketplace add lyndonkl/claude
/plugin install thinking-frameworks-skills@thinking-frameworks-marketplace
```

> **Note:** [`markdown-to-pdf`](skills/markdown-to-pdf/SKILL.md) needs `pandoc` and a LaTeX engine. See [Optional dependencies](#optional-native-dependencies) below.

For the tested Claude Code baseline, update commands, and migration from earlier plugin versions, see [Compatibility and upgrades](docs/compatibility-and-upgrades.md). Plugin versions and Claude Code versions are separate. Repository checks and local script tests have run; live Claude delegation and end-to-end workflow acceptance remain unverified. Specialized workflows also require their documented workspace inputs and dependencies.

---

## I want to…

Pick the fastest entry point for what you're trying to do. Start with an **agent** for a complete workflow or specialist task, or invoke **skills** directly for individual methods. The catalog uses short names; see [Using skills and agents](#using-skills-and-agents) for the names to use with each installation method.

| I want to… | Start here |
|---|---|
| Value a company / analyze an M&A target / plan an IPO / evaluate a project | [`valuation-orchestrator`](agents/valuation-orchestrator.md) — main-session entry point, routes to 14 specialists |
| Research a thematic macro trend cluster (AI compute cycle, demographic shift, climate transition, etc.) | [`macroeconomic-analyst`](agents/macroeconomic-analyst.md) |
| Reverse-engineer a real product's vision / strategy / tactics from public material, explained so a newcomer can follow it | [`product-strategist`](agents/product-strategist.md) |
| Decide how to allocate capital (debt / dividends / projects) | [`valuation-orchestrator`](agents/valuation-orchestrator.md) in `corporate-finance` mode |
| Manage my Yahoo Fantasy Baseball team | [`mlb-fantasy-coach`](agents/mlb-fantasy-coach.md) + 6 MLB specialists |
| Run my FIFA World Cup Fantasy squad (evolutionary boards — agents propose, you decide) | [`wc-director`](agents/wc-director.md) in the main session + 9 team agents |
| Run my household finances from PDF statements (drop in, briefing + dashboard out) | [`household-cfo`](agents/household-cfo.md) + 8 household specialists |
| Write a paper / grant / recommendation letter | [`scientific-writing-editor`](agents/scientific-writing-editor.md) |
| Develop an idea, explore a true story or check a draft | [`writing-assistant`](agents/writing-assistant.md) with the [writing checklist](skills/writing-checklist/resources/checklist.md) |
| Produce a validated nonfiction plan or draft scenes from that plan | [`narrative-architect`](agents/narrative-architect.md) → [`scenewright`](agents/scenewright.md) |
| Forecast an outcome; assess calibration when resolved forecasts are available | [`superforecaster`](agents/superforecaster.md) |
| Learn an unfamiliar codebase from its first working version and keep a private record of its design | Claude Code [`architecture-guide`](agents/architecture-guide.md) or Codex [`$architecture-study`](skills/architecture-study/SKILL.md) — [start or resume](docs/architecture-workflow.md) |
| Practice finding a pattern or testing an analogy from unfamiliar material | [`abstraction-coach`](agents/abstraction-coach.md) |
| Reason through a chart, design a dashboard or review an interface | [`cognitive-design-architect`](agents/cognitive-design-architect.md) |
| Build a GraphRAG / knowledge-graph retrieval system | [`graphrag-specialist`](agents/graphrag-specialist.md) |
| Design equivariant / symmetry-aware neural networks | [`geometric-deep-learning-architect`](agents/geometric-deep-learning-architect.md) |
| Build geometric intuition for ML math (attention, PCA, eigenvectors, high-dim spaces) | [`math-intuition-coach`](agents/math-intuition-coach.md) |
| Get a weekly digest of new bioRxiv / medRxiv / PubMed / arXiv papers (life sciences + CS / ML) against my keyword watchlist | Main session coordinates [`literature-scan-coach`](agents/literature-scan-coach.md) → [`paper-extractor`](agents/paper-extractor.md) → [`paper-synthesizer`](agents/paper-synthesizer.md); [workflow](docs/literature-workflow.md) |
| Grow my Substack / publish intuition-first ML & systems essays | [`librarian`](agents/librarian.md), [`intuition-builder`](agents/intuition-builder.md), [`editor`](agents/editor.md) + 6 more |
| Learn ML-driven crop genetics / genomic selection (experiential study → notes → publish in public) | [`biostat-tutor`](agents/biostat-tutor.md), [`biostat-assessor`](agents/biostat-assessor.md), [`biostat-editor`](agents/biostat-editor.md) + 6 more |
| Build a personalized schedule for a conference (ingest the program → cluster themes → a few grounded questions → optimized plan) | [`conf-director`](agents/conf-director.md) in the main session + stage workers |
| Run a gated research pipeline where every number is sourced, attacked, and verified before anything is built on it | [`market-era-historian`](agents/market-era-historian.md), [`series-archaeologist`](agents/series-archaeologist.md), [`mechanism-analyst`](agents/mechanism-analyst.md), [`claim-verifier`](agents/claim-verifier.md), [`stage-auditor`](agents/stage-auditor.md) |
| Use just one tool (no agent) | Browse the [Skills Index](#skills-index) below |

## How the pieces fit together

```mermaid
flowchart LR
    U([What do you need?]) --> D{Task}
    D -->|Value / analyze a company| CA[valuation-orchestrator<br/>+ 14 finance specialists]
    D -->|Analyze a product| PS[product-strategist]
    D -->|Explore a story or review a draft| WA[writing-assistant]
    D -->|Learn a codebase| AH[architecture-guide<br/>+ 2 specialists]
    D -->|Discover a pattern| AC[abstraction-coach]
    D -->|Scientific writing| SW[scientific-writing-editor]
    D -->|Formal nonfiction plan and scenes| NA[narrative-architect<br/>scenewright]
    D -->|Forecast / decide| SF[superforecaster]
    D -->|Design / visualize| CD[cognitive-design-architect]
    D -->|Fantasy baseball| MLB[mlb-fantasy-coach<br/>+ 6 specialists]
    D -->|World Cup fantasy| WC[wc-director<br/>+ 9 team agents]
    D -->|Household finances| HF[household-cfo<br/>+ 8 specialists]
    D -->|Knowledge retrieval| GR[graphrag-specialist]
    D -->|Symmetry-aware ML| GDL[geometric-deep-<br/>learning-architect]
    D -->|Math intuition| MI[math-intuition-<br/>coach]
    D -->|Weekly paper digest| LSC[Main session coordinates<br/>literature-scan-coach → paper-extractor<br/>→ paper-synthesizer]
    D -->|Learn crop genomics| BIO[biostat-tutor<br/>+ 8 specialists]
    D -->|Plan a conference| CONF[conf-director main session<br/>+ stage workers]
    D -->|Gated research pipeline| RP[market-era-historian<br/>series-archaeologist<br/>mechanism-analyst<br/>claim-verifier<br/>stage-auditor]
    D -->|One-off tool| SK[Skills Index ▾]
    CA & PS & WA & AH & AC & SW & NA & SF & CD & MLB & WC & HF & GR & GDL & MI & LSC & BIO & CONF & RP --> S[(283 skills)]
    SK --> S
```

---

<a id="orchestrating-agents"></a>

## Agents

Agents include main-session orchestrators and specialist workers. Each agent's page defines its purpose, methods, and workflow; use the documented launch mode when delegation requires a main-session coordinator.

| Agent | Domain |
|---|---|
| [**writing-assistant**](agents/writing-assistant.md) | Bring an idea, notes or a draft. Ask for “coaching only” to keep the writing yours. The assistant tracks decisions and flags gaps. |
| [**architecture-guide**](agents/architecture-guide.md) | Coordinate a study in Claude Code or advise the coordinating Codex parent on the next milestone. |
| [**architecture-cartographer**](agents/architecture-cartographer.md) | Map one historical workflow to its components, decisions, code and tests. |
| [**architecture-reviewer**](agents/architecture-reviewer.md) | Challenge a contract or proposed redesign with a counterexample. |
| [**abstraction-coach**](agents/abstraction-coach.md) | Compare observations, propose your own explanation and find a case that might change your mind. |
| [**scientific-writing-editor**](agents/scientific-writing-editor.md) | Manuscripts, grants, letters, reviewer responses, career docs |
| [**narrative-architect**](agents/narrative-architect.md) | Validates a formal nonfiction plan against the reporting. Also available for a second opinion. |
| [**scenewright**](agents/scenewright.md) | Checks the plan and sources before drafting authorized scenes. Also available for a second opinion. |
| [**superforecaster**](agents/superforecaster.md) | Forecasting and probability via 5-phase calibrated pipeline |
| [**cognitive-design-architect**](agents/cognitive-design-architect.md) | Visualization design and coaching, perception, information architecture, D3 and design review |
| [**geometric-deep-learning-architect**](agents/geometric-deep-learning-architect.md) | Symmetry discovery → group ID → equivariant architecture |
| [**math-intuition-coach**](agents/math-intuition-coach.md) | 3Blue1Brown-style geometric intuition for any ML/data math (attention, PCA, gradients, high-dim spaces) |
| [**literature-scan-coach**](agents/literature-scan-coach.md) | Search worker: one query/window across four sources; returns deduped records and source diagnostics in a JSON envelope; writes no files |
| [**paper-extractor**](agents/paper-extractor.md) | Extraction worker: one paper and one pass depth per call; writes inspectional/content/deep-reading notes and returns the file path |
| [**paper-synthesizer**](agents/paper-synthesizer.md) | Synthesis worker: Mode A turns extraction notes into one paper summary; Mode B clusters KEEP summaries into a digest and papers list. The parent owns fetching, filtering, and sequencing |
| [**skill-creator**](agents/skill-creator.md) | Applies a six-step workflow to turn a methodology document into a Claude Code skill, with supporting resources and a rubric when the task needs them |
| [**graphrag-specialist**](agents/graphrag-specialist.md) | Knowledge graph construction, embedding fusion, retrieval orchestration |
| [**valuation-orchestrator**](agents/valuation-orchestrator.md) | Company and project analysis entry point. Classifies the mandate, checks supported routes and inputs, and coordinates 14 specialists |
| [**company-diagnostician**](agents/company-diagnostician.md) | Classifies the company and compiles the hard constraints that bind every later stage |
| [**financial-data-collector**](agents/financial-data-collector.md) | Gathers filings, market data and reference tables; reports gaps honestly |
| [**business-narrative-analyst**](agents/business-narrative-analyst.md) | Builds the business story and converts it into valuation drivers |
| [**financial-statement-analyst**](agents/financial-statement-analyst.md) | Capitalizes leases and R&D, strips one-offs, restates EBIT and capital together |
| [**cost-of-capital-analyst**](agents/cost-of-capital-analyst.md) | Riskfree rate, equity risk premium, bottom-up beta, synthetic rating, WACC |
| [**intrinsic-valuation-analyst**](agents/intrinsic-valuation-analyst.md) | Runs the DCF to a value per share, then says what the market price assumes |
| [**relative-valuation-analyst**](agents/relative-valuation-analyst.md) | Prices against peers and the market; says when a multiple is not usable |
| [**special-situations-analyst**](agents/special-situations-analyst.md) | Banks, pre-revenue, distressed, private and cyclical analysis; checks branch-specific inputs and available methods before reporting a value |
| [**capital-structure-analyst**](agents/capital-structure-analyst.md) | How much debt the firm should carry, and what kind |
| [**payout-policy-analyst**](agents/payout-policy-analyst.md) | Whether the company returns the right amount of cash to its owners |
| [**investment-analyst**](agents/investment-analyst.md) | Projects and acquisitions on incremental cash flows; control and synergy |
| [**real-options-analyst**](agents/real-options-analyst.md) | Values genuine optionality, and rejects the candidates that only look like options |
| [**valuation-critic**](agents/valuation-critic.md) | Attacks the finished analysis and raises findings; never edits the work it reviews |
| [**investment-reconciler**](agents/investment-reconciler.md) | Reconciles every strand into a verdict and writes the report |
| [**macroeconomic-analyst**](agents/macroeconomic-analyst.md) | Deep thematic research on one trend cluster — sub-trends, value chains, beneficiary archetypes, pricing-in assessment, watch-indicators |
| [**product-strategist**](agents/product-strategist.md) | Outside-in analysis of a real product — vision, strategy, tactics, operational surface, strategist verdict. Every bet graded by the evidence behind it, every term unpacked for a reader with no background |
| [**mlb-fantasy-coach**](agents/mlb-fantasy-coach.md) | Primary Yahoo Fantasy Baseball orchestrator; morning briefs |
| [**mlb-lineup-optimizer**](agents/mlb-lineup-optimizer.md) | Daily start/sit with advocate + critic variants |
| [**mlb-waiver-analyst**](agents/mlb-waiver-analyst.md) | Weekly add/drop and FAAB bid sizing |
| [**mlb-streaming-strategist**](agents/mlb-streaming-strategist.md) | Weekly pitching plan, two-start SPs, spot starts |
| [**mlb-trade-analyzer**](agents/mlb-trade-analyzer.md) | On-demand trade offer evaluation with always-counter ladder |
| [**mlb-category-strategist**](agents/mlb-category-strategist.md) | Weekly push/punt plan across the 10 H2H categories |
| [**mlb-playoff-planner**](agents/mlb-playoff-planner.md) | Playoff positioning using the supplied season calendar, playoff weeks, and trade deadline |
| [**wc-director**](agents/wc-director.md) | FIFA World Cup Fantasy main-thread orchestrator — runs the evolutionary generation loop, presents decision boards, the manager decides |
| [**wc-strategist**](agents/wc-strategist.md) | Population member — one archetype genotype per parallel spawn, builds a complete candidate squad/plan |
| [**wc-evolution-engine**](agents/wc-evolution-engine.md) | Fitness, variance-clique selection, building-block crossover + repair, mutation, diversity guard |
| [**wc-synthesis**](agents/wc-synthesis.md) | Lens fan-in reconciler — integrates advocate/critic verdicts, preserves residual dissent, never argmaxes |
| [**wc-scout**](agents/wc-scout.md) | Player minutes/role/set-piece/fitness data spine via live web search |
| [**wc-fixture-analyst**](agents/wc-fixture-analyst.md) | Fixture difficulty, progression odds (2026 best-thirds math), mismatches, swing calendar |
| [**wc-squad-architect**](agents/wc-squad-architect.md) | Feasibility, value-per-million, transfers, Wildcard rebuild scoping, fragility scan |
| [**wc-matchday-tactician**](agents/wc-matchday-tactician.md) | XI, captain ladder, bench order by kickoff, manual-sub triggers — the in-round 20–40 pts edge |
| [**wc-chip-strategist**](agents/wc-chip-strategist.md) | Times the five chips across the tournament horizon (deploy vs hold) |
| [**wc-ownership-analyst**](agents/wc-ownership-analyst.md) | Effective ownership, template vs differential, field over-concentration, mini-league rival leverage |
| [**household-cfo**](agents/household-cfo.md) | Master orchestrator + synthesizer for the household finance team; runs per-drop, monthly, and ad-hoc chat |
| [**household-intake-classifier**](agents/household-intake-classifier.md) | Per-PDF document classification + manifest + account matching |
| [**household-bookkeeper**](agents/household-bookkeeper.md) | PDF → reconciled, deduplicated, categorized JSON store with append-only commit |
| [**household-spending-analyst**](agents/household-spending-analyst.md) | Category trends, recurring detection, 60-day cash-flow forecast, seasonal calendar |
| [**household-bills-vigilance**](agents/household-bills-vigilance.md) | Missed bills, duplicate / fraud / anomaly / fee scans with severity-tagged alerts |
| [**household-savings-debt**](agents/household-savings-debt.md) | Goals, emergency fund, debt strategy, mortgage prepay math, rewards optimization |
| [**household-investment-retirement**](agents/household-investment-retirement.md) | Portfolio drift, contribution optimization, TLH with wash-sale awareness, retirement projection |
| [**household-tax-compliance**](agents/household-tax-compliance.md) | Document tracking, deduction tracker, HSA receipt vault, year-end packet for CPA |
| [**household-dashboard-designer**](agents/household-dashboard-designer.md) | Weekly static HTML dashboard with cognitive-design + storytelling + fallacy guard |
| [**librarian**](agents/librarian.md) | Ingest + tag + index a Substack writer's corpus; topic ledger maintenance |
| [**intuition-builder**](agents/intuition-builder.md) | 5 distinct framings (everyday / physical / contrarian / historical / counterfactual) per technical topic |
| [**editor**](agents/editor.md) | Reviews structure, then voice, for the exact draft. Keeps earlier reports. |
| [**distribution-translator**](agents/distribution-translator.md) | Turn published essays into Substack Note / X thread / LinkedIn post / cross-post blurb |
| [**growth-analyst**](agents/growth-analyst.md) | Weekly Substack CSV → rolling baseline → attribution → per-section report |
| [**trend-scout**](agents/trend-scout.md) | Weekly ML/systems signal digest from ~35 curated intuition-first sources |
| [**technical-reviewer**](agents/technical-reviewer.md) | Checks the claims in the [approved saved draft](docs/substack-workspace.md#technical-review-after-approval) against primary sources. |
| [**curator**](agents/curator.md) | Every 4-6 weeks: section map maintenance; active + reactive; handles per-section voice overlays |
| [**growth-strategist**](agents/growth-strategist.md) | Quarterly (rolling 13-week) strategic zoomout with uncomfortable questions and kill list |
| [**biostat-tutor**](agents/biostat-tutor.md) | Socratic experiential (Kolb) tutor for one learning module; never summarizes — draws the claim out and routes it to an evergreen note |
| [**biostat-assessor**](agents/biostat-assessor.md) | Closed-book Bloom-tagged probing; mastery banding; expanding-interval spaced-repetition scheduling |
| [**biostat-lab**](agents/biostat-lab.md) | Lab + project mentor; designs and reviews experiential genomics projects; enforces cross-validation and predict-then-check |
| [**biostat-coach**](agents/biostat-coach.md) | Curriculum coach; tracks phase/module progress and pacing; surfaces the spaced-repetition queue |
| [**biostat-scribe**](agents/biostat-scribe.md) | Generative vault-style note/post writer from the learner's own evergreen claims (provenance-tracked) |
| [**biostat-editor**](agents/biostat-editor.md) | Advisory-only editor for dictated essays — directs structure, flags grammar, suggests language; never rewrites unless told (read-only by design) |
| [**biostat-emergence**](agents/biostat-emergence.md) | Bottom-up clustering of evergreen notes into structure notes (4+ to form a cluster, >12 to split) |
| [**biostat-health**](agents/biostat-health.md) | Vault + curriculum health audit — orphans, duplicate claims, weak titles, status drift, overdue reviews |
| [**biostat-viz**](agents/biostat-viz.md) | Interactive D3 genetics/genomics visualizations for the docs/ site; delegates design review to cognitive-design-architect |
| [**conf-director**](agents/conf-director.md) | Conference-schedule pipeline orchestrator — runs ingest → cluster → elicit → schedule, gates on per-stage confidence, guards its invariants, surfaces conflicts, never auto-commits (reusable across conferences) |
| [**conf-program-ingestor**](agents/conf-program-ingestor.md) | Stage 1 — parses a conference program into confidence-scored event records + axes; fans out enrichment |
| [**conf-enrichment-researcher**](agents/conf-enrichment-researcher.md) | Isolated web-research sub-worker — thickens one thin abstract with provenance + confidence |
| [**conf-theme-cartographer**](agents/conf-theme-cartographer.md) | Stage 2 — embed-then-label clustering into 6–8 themes + outlier bucket + soft multi-membership affinities |
| [**conf-preference-elicitor**](agents/conf-preference-elicitor.md) | Standalone main-session preference interview; the director applies the same elicitation skill itself in Stage 3 |
| [**conf-schedule-optimizer**](agents/conf-schedule-optimizer.md) | Stage 4 — constraint optimization under user-owned weights; protects contiguous free time; surfaces unbreakable conflicts |
| [**market-era-historian**](agents/market-era-historian.md) | Reconstructs how a market worked in one bounded period — fills a provided field schema with sourced, calibrated claims; built for parallel fan-out across periods |
| [**series-archaeologist**](agents/series-archaeologist.md) | Assembles decades-long datasets from incompatible sources — per-point provenance, a concordance of definitional breaks, documented bridges, no silent splices |
| [**mechanism-analyst**](agents/mechanism-analyst.md) | Worked-number analysis of a market mechanism or deal economics vs named rivals — machine-checkable arithmetic plus a simulation-ready parameterization |
| [**claim-verifier**](agents/claim-verifier.md) | Refute-first adversarial verification of a claim batch — independent re-sourcing, re-derivation, interval and grade challenge; confirmed / adjusted / rejected / unverified |
| [**stage-auditor**](agents/stage-auditor.md) | The automated gate between pipeline stages — runs a contract's deterministic checks, judges the rest, emits pass/fail plus a remediation payload; audits, never repairs |

---

## Optional native dependencies

Some workflows run Python scripts or external command-line tools. Installing the plugin supplies the skill files, but each workflow may also need packages, tools, input data, or configuration. Check the skill's instructions before running it; missing-dependency behavior varies by workflow.

The table covers the architecture study, PDF renderer and bundled conference runners. Install Python packages into the environment used to run the scripts. Other skills may require external services or project-specific inputs; this is not a complete setup checklist for every agent.

### Workflow dependencies

| Skill / runner | Requirements | When needed / fallback | Setup |
|---|---|---|---|
| [`architecture-history`](skills/architecture-history/SKILL.md) and [`architecture-views`](skills/architecture-views/SKILL.md) | Git, Python 3.12 with SQLite, `jsonschema>=4.18,<5` | Required for validated storage and generated views. An unsaved walkthrough is still possible. | [Study setup](docs/architecture-workflow.md) |
| [`markdown-to-pdf`](skills/markdown-to-pdf/SKILL.md) | `pandoc` and a LaTeX engine (`xelatex`) | Required for PDF rendering. Missing tools stop the render with installation instructions; the markdown report remains available. | Follow the skill's macOS or Linux installation instructions. |
| [`conf-schedule-optimization`](skills/conf-schedule-optimization/SKILL.md), bundled [`schedule.py`](skills/conf-schedule-optimization/resources/schedule.py) | Python 3 standard library | The bundled greedy/local-search runner requires no external packages or solver. The calling agent also describes a reasoned greedy/repair fallback. | No package installation needed |
| [`conf-theme-clustering`](skills/conf-theme-clustering/SKILL.md), bundled [`cluster.py`](skills/conf-theme-clustering/resources/cluster.py) | Python 3, `numpy`, `sentence-transformers`, `umap-learn`, `hdbscan`, `scikit-learn` | Required for the embedding pipeline. If libraries are missing, the script reports them and the agent can use the documented reasoning-based fallback. | In the runner's Python environment: `python3 -m pip install numpy sentence-transformers umap-learn hdbscan scikit-learn` |

### Agents that invoke these skills

- [`architecture-guide`](agents/architecture-guide.md) uses `architecture-history` and `architecture-views` for its local study.
- [`product-strategist`](agents/product-strategist.md) uses `markdown-to-pdf` for its optional PDF deliverable; its primary report is markdown.
- [`conf-theme-cartographer`](agents/conf-theme-cartographer.md) uses `conf-theme-clustering` and records whether the embedding or reasoning-based method ran.
- [`conf-schedule-optimizer`](agents/conf-schedule-optimizer.md) uses `conf-schedule-optimization` for the conference schedule.

The scripts in [`knowledge/tools/`](knowledge/tools/) and [`knowledge/spreadsheets/`](knowledge/spreadsheets/) rebuild reference assets and have separate dependencies, including `pypdf`, `openpyxl`, and `xlrd`. These are authoring utilities; their packages are needed when running those rebuild scripts.

---

## Skills Index

**283 skills** across 8 super-categories. Each entry opens its `SKILL.md`, which contains the instructions and links to any supporting resources.

<details>
<summary><b>🧠 Thinking & Decisions</b> — decision-making, problem-solving, estimation, dialogue, ideation, learning (37 skills)</summary>

### Strategy & decision-making

- **[decision-matrix](skills/decision-matrix/SKILL.md)** — Compare options against weighted criteria to pick defensibly.
- **[expected-value](skills/expected-value/SKILL.md)** — Weight outcomes by probability to choose under uncertainty.
- **[bayesian-reasoning-calibration](skills/bayesian-reasoning-calibration/SKILL.md)** — Update probabilities with evidence and calibrate confidence.
- **[heuristics-and-checklists](skills/heuristics-and-checklists/SKILL.md)** — Prevent recurring errors with fast rules and 5–9 item checklists.
- **[hypotheticals-counterfactuals](skills/hypotheticals-counterfactuals/SKILL.md)** — Stress-test decisions with "what if" scenarios and premortems.
- **[kill-criteria-exit-ramps](skills/kill-criteria-exit-ramps/SKILL.md)** — Define when to stop a project before sunk cost traps you.
- **[alignment-values-north-star](skills/alignment-values-north-star/SKILL.md)** — Connect daily choices to a shared North Star and values.
- **[environmental-scanning-foresight](skills/environmental-scanning-foresight/SKILL.md)** — Spot weak signals and plan scenarios via PESTLE.
- **[portfolio-roadmapping-bets](skills/portfolio-roadmapping-bets/SKILL.md)** — Size and sequence H1/H2/H3 bets with 70-20-10 balance.
- **[prioritization-effort-impact](skills/prioritization-effort-impact/SKILL.md)** — Sort a backlog into Quick Wins, Big Bets, Time Sinks.
- **[project-risk-register](skills/project-risk-register/SKILL.md)** — Identify, score, and monitor project risks by probability × impact.
- **[prototyping-pretotyping](skills/prototyping-pretotyping/SKILL.md)** — Validate demand cheaply before building via fake doors and MVPs.
- **[postmortem](skills/postmortem/SKILL.md)** — Turn failures into learning with blameless timelines and SMART actions.
- **[strategy-and-competitive-analysis](skills/strategy-and-competitive-analysis/SKILL.md)** — Build strategy using Rumelt's kernel, Porter, Blue Ocean, Playing to Win.

### Problem-solving & analysis

- **[decomposition-reconstruction](skills/decomposition-reconstruction/SKILL.md)** — Break complex systems into parts, then recompose with insight.
- **[causal-inference-root-cause](skills/causal-inference-root-cause/SKILL.md)** — Distinguish causation from correlation; find true root causes.
- **[abstraction-concrete-examples](skills/abstraction-concrete-examples/SKILL.md)** — Move between abstract principle and concrete example to clarify.
- **[layered-reasoning](skills/layered-reasoning/SKILL.md)** — Reason consistently across strategic / tactical / operational layers.
- **[negative-contrastive-framing](skills/negative-contrastive-framing/SKILL.md)** — Define fuzzy criteria by showing what they are NOT.
- **[synthesis-and-analogy](skills/synthesis-and-analogy/SKILL.md)** — Integrate sources and transfer insights across domains.
- **[systems-thinking-leverage](skills/systems-thinking-leverage/SKILL.md)** — Find leverage points in feedback loops and system archetypes.

### Estimation & forecasting

- **[estimation-fermi](skills/estimation-fermi/SKILL.md)** — Produce order-of-magnitude estimates via decomposition and bounding.
- **[reference-class-forecasting](skills/reference-class-forecasting/SKILL.md)** — Anchor predictions in base rates from similar past events.
- **[forecast-premortem](skills/forecast-premortem/SKILL.md)** — Stress-test a forecast by assuming it failed; surface tail risks.
- **[scout-mindset-bias-check](skills/scout-mindset-bias-check/SKILL.md)** — Detect and remove bias with reversal tests and confidence audits.
- **[chain-estimation-decision-storytelling](skills/chain-estimation-decision-storytelling/SKILL.md)** — Chain Fermi estimation → EV → narrative into a recommendation.

### Dialogue & deliberation

- **[deliberation-debate-red-teaming](skills/deliberation-debate-red-teaming/SKILL.md)** — Stress-test plans via Oxford debate, fishbowl, devil's advocate.
- **[dialectical-mapping-steelmanning](skills/dialectical-mapping-steelmanning/SKILL.md)** — Steelman both sides and synthesize a principled third way.
- **[chain-roleplay-debate-synthesis](skills/chain-roleplay-debate-synthesis/SKILL.md)** — Multi-expert roleplay and debate for complex decisions.
- **[role-switch](skills/role-switch/SKILL.md)** — Analyze decisions from each stakeholder's perspective to find alignment.

### Ideation & creativity

- **[brainstorm-diverge-converge](skills/brainstorm-diverge-converge/SKILL.md)** — Generate many ideas, cluster, then narrow via dot voting.
- **[constraint-based-creativity](skills/constraint-based-creativity/SKILL.md)** — Turn limitations into creative fuel via strategic constraints.
- **[morphological-analysis-triz](skills/morphological-analysis-triz/SKILL.md)** — Systematically explore design space and resolve contradictions.

### Productivity & learning

- **[focus-timeboxing-8020](skills/focus-timeboxing-8020/SKILL.md)** — Protect attention with Pareto, Pomodoro, and deep-work blocks.
- **[memory-retrieval-learning](skills/memory-retrieval-learning/SKILL.md)** — Build durable retention via spaced repetition and retrieval practice.
- **[socratic-teaching-scaffolds](skills/socratic-teaching-scaffolds/SKILL.md)** — Teach via strategic questions and fading scaffolds.
- **[abstraction-learning](skills/abstraction-learning/SKILL.md)** teaches pattern recognition with contrasting cases, hints, predictions and practice in a new setting.
- **[meta-prompt-engineering](skills/meta-prompt-engineering/SKILL.md)** — Turn vague prompts into reliable, structured, verifiable ones.

</details>

<details>
<summary><b>🔬 Research & Evidence</b> — research design, evidence evaluation, rubrics, ethics, reading methodology, literature scan (17 skills)</summary>

### Research design & evaluation

- **[discovery-interviews-surveys](skills/discovery-interviews-surveys/SKILL.md)** — Run unbiased JTBD interviews and surveys with thematic coding.
- **[design-of-experiments](skills/design-of-experiments/SKILL.md)** — Design rigorous factorial, RSM, and Taguchi experiments.
- **[domain-research-health-science](skills/domain-research-health-science/SKILL.md)** — Formulate PICOT questions and GRADE clinical evidence.
- **[research-claim-map](skills/research-claim-map/SKILL.md)** — Verify claims via triangulation, source grading, confidence calibration.
- **[ethics-safety-impact](skills/ethics-safety-impact/SKILL.md)** — Assess harms, fairness, and mitigations across stakeholders.
- **[evaluation-rubrics](skills/evaluation-rubrics/SKILL.md)** — Design rubrics with calibrated scales and inter-rater reliability.

### Reading methodology (Adler-style; reusable across paper extraction, skill creation, evidence triage)

- **[inspectional-reading](skills/inspectional-reading/SKILL.md)** — Level 1. First-level systematic skim — classify document type, decide whether deeper reading is worth it. Adler's "How to Read a Book" Level 1, generalized.
- **[structural-analysis](skills/structural-analysis/SKILL.md)** — Level 2. Classify content (practical vs theoretical, structure type, completeness 1-5), state unity in one sentence, enumerate parts, define problems. Adler's analytical-reading first stage.
- **[component-extraction](skills/component-extraction/SKILL.md)** — Level 3. Section-by-section extraction of terms, propositions, arguments, solutions. Reading-strategy selection (section-based / windowing / targeted) for the right document size.
- **[synthesis-application](skills/synthesis-application/SKILL.md)** — Level 4. Completeness + logic + applicability gate after component extraction; produces GO / GO_WITH_GAPS / NO_GO verdict. Adler's "Is it true? What of it?" pass.
- **[skill-construction](skills/skill-construction/SKILL.md)** — Construction step. Build SKILL.md + resources + rubric from extracted components at appropriate complexity (Level 1-3).
- **[paper-three-pass-extraction](skills/paper-three-pass-extraction/SKILL.md)** — Three-pass + Five Cs extraction methodology specifically for academic papers. Wraps inspectional-reading as Pass 1; adds Pass 2 (content grasp via structural-analysis + component-extraction) and Pass 3 (deep understanding). Powers the `paper-extractor` agent.

### Literature scan

Domain-neutral primitives for a paper-digest workflow. A main Claude session or project-specific parent coordinates `literature-scan-coach`, `paper-extractor`, and the two modes of `paper-synthesizer`; no end-to-end literature director is bundled. The parent owns query expansion, cross-query dedupe, relevance decisions, and project files. See the [invocation guide and acceptance checks](docs/literature-workflow.md).

- **[fetch-preprint-recent](skills/fetch-preprint-recent/SKILL.md)** — Fetch bioRxiv / medRxiv preprints for a date window with cursor pagination and client-side keyword filter.
- **[fetch-pubmed-recent](skills/fetch-pubmed-recent/SKILL.md)** — Fetch PubMed records for a date window via PubMed MCP when available, E-utilities fallback otherwise.
- **[fetch-arxiv-recent](skills/fetch-arxiv-recent/SKILL.md)** — Fetch arXiv papers for a date window with optional category restriction (cs.LG, cs.CL, stat.ML, q-bio.QM, etc.); Atom XML parsing.
- **[paper-relevance-filter](skills/paper-relevance-filter/SKILL.md)** — Score candidate papers KEEP / REVIEW / DROP on match strength + criteria fit + novelty against last-4-weeks history.
- **[paper-cluster-by-theme](skills/paper-cluster-by-theme/SKILL.md)** — Group filtered papers into 2-5 argument-shaped clusters before synthesis.

</details>

<details>
<summary><b>✍️ Communication & Writing</b> — writing pipeline, narrative architecture and craft, scientific writing, audience adaptation, analyst voice, PDF rendering (36 skills)</summary>

### General writing

- **[writing-checklist](skills/writing-checklist/SKILL.md)** tracks the choices in a piece from the first idea through final review.
- **[writing-structure-planner](skills/writing-structure-planner/SKILL.md)** — Plan writing architecture via McPhee's structural diagramming.
- **[writing-revision](skills/writing-revision/SKILL.md)** — Run the three-pass revision: clutter, cognitive load, rhythm.
- **[writing-stickiness](skills/writing-stickiness/SKILL.md)** — Make messages memorable using the Heath SUCCESs framework.
- **[writing-pre-publish-checklist](skills/writing-pre-publish-checklist/SKILL.md)** — Final 6-section quality gate before publishing.
- **[communication-storytelling](skills/communication-storytelling/SKILL.md)** — Craft narratives using arcs, tension, and audience framing.
- **[translation-reframing-audience-shift](skills/translation-reframing-audience-shift/SKILL.md)** — Adapt content for a new audience without losing accuracy.
- **[one-pager-prd](skills/one-pager-prd/SKILL.md)** — Write concise one-pagers and PRDs for stakeholder alignment.
- **[strategist-voice](skills/strategist-voice/SKILL.md)** — Apply the analyst-grade house style for long-form strategist reports: no em dashes, footnoted citations, opinion via phrasing.
- **[markdown-to-pdf](skills/markdown-to-pdf/SKILL.md)** — Render a finished markdown report to PDF via pandoc and xelatex with analyst-style typography. *Requires `pandoc` and a LaTeX engine installed locally — see [Optional native dependencies](#optional-native-dependencies).*

### Narrative architecture & craft (20)

*Storycraft coaching*

- **[story-discovery](skills/story-discovery/SKILL.md)** helps you find a working theme, choose a narrative form and medium, plan reporting and trace a protagonist’s choices through conflict and resolution.
- **[story-arc-review](skills/story-arc-review/SKILL.md)** helps you choose the turns, scenes and subplots that fit a short or long narrative. Explore pacing, crisis, resolution and aftermath.
- **[narrative-viewpoint](skills/narrative-viewpoint/SKILL.md)** compares observers, grammatical person, stance, distance and the limits of the evidence.
- **[narrative-voice-and-style](skills/narrative-voice-and-style/SKILL.md)** explores what readers hear in the telling. Compare first person, distance, tone and metaphor in [published examples](skills/narrative-voice-and-style/resources/voice-examples.md).
- **[narrative-characterization](skills/narrative-characterization/SKILL.md)** helps you decide which choices, words and details reveal what a person wants. Explore [examples from nonfiction](skills/narrative-characterization/resources/character-examples.md).

Start with the [writing assistant](agents/writing-assistant.md). It brings in the [relevant methods](skills/writing-checklist/resources/methods.md) and keeps track of your choices. Describe what you need in your own words. If you ask for a second opinion, the assistant identifies the reviewer. You decide what to share.

*Choosing a structure*

- **[narrative-evidence-ledger](skills/narrative-evidence-ledger/SKILL.md)** records what each source supports, where accounts disagree and which claims to leave out.
- **[narrative-form-triage](skills/narrative-form-triage/SKILL.md)** asks whether the material supports a story, an explanation or more reporting.
- **[narrative-arc-mapping](skills/narrative-arc-mapping/SKILL.md)** tests each proposed turn against the evidence. Leave a step open when the record cannot support it.
- **[narrative-opposition-web](skills/narrative-opposition-web/SKILL.md)** compares what the people involved wanted and what stood in their way.
- **[mcphee-structure-derivation](skills/mcphee-structure-derivation/SKILL.md)** compares chronological and thematic arrangements of your notes.
- **[systemic-protagonist](skills/systemic-protagonist/SKILL.md)** traces how a market or institution changed and identifies who made the decisions.

*Scenes and sentences*

- **[scene-construction-scam](skills/scene-construction-scam/SKILL.md)** helps you choose and report a scene. Compare [worked examples](skills/scene-construction-scam/resources/scene-examples.md) of setting, texture and atmosphere. See [how to pause for background and return to the action](skills/scene-construction-scam/resources/action-examples.md). Compare [dialogue with remembered speech and internal monologue](skills/scene-construction-scam/resources/dialogue-examples.md). The production workflow checks what you can reconstruct from sources.
- **[ladder-of-abstraction](skills/ladder-of-abstraction/SKILL.md)** helps you infer patterns from observations, check a transfer to another field and move between a concrete scene and a wider claim. Includes a separate draft audit.
- **[prose-force-and-rhythm](skills/prose-force-and-rhythm/SKILL.md)** checks sentence choices while preserving uncertainty and attribution.
- **[reader-first-prose](skills/reader-first-prose/SKILL.md)** identifies what needs explaining and where an image helps the reader understand a fact.
- **[term-interrogation](skills/term-interrogation/SKILL.md)** asks what key terms mean in the document and where their meaning changes.
- **[numbers-in-narrative](skills/numbers-in-narrative/SKILL.md)** checks units, comparisons and what a figure means for the people in the story.

*Checking a formal plan or draft*

- **[narrative-fidelity-audit](skills/narrative-fidelity-audit/SKILL.md)** traces claims, quotations and descriptions of private thoughts to sources.
- **[narrative-fallacy-guard](skills/narrative-fallacy-guard/SKILL.md)** asks what was knowable at the time and what omitted evidence might change the interpretation.
- **[narrative-handoff-contract](skills/narrative-handoff-contract/SKILL.md)** defines how the architect shares a validated plan with a writer and how to report missing evidence.

### Scientific & academic writing

- **[scientific-manuscript-review](skills/scientific-manuscript-review/SKILL.md)** — Edit IMRaD research manuscripts for clarity and rigor.
- **[grant-proposal-assistant](skills/grant-proposal-assistant/SKILL.md)** — Assist NIH / NSF grant writing with Specific Aims + Strategy.
- **[academic-letter-architect](skills/academic-letter-architect/SKILL.md)** — Craft evidence-based recommendation and nomination letters.
- **[scientific-email-polishing](skills/scientific-email-polishing/SKILL.md)** — Polish editor letters, reviewer responses, collaboration emails.
- **[scientific-clarity-checker](skills/scientific-clarity-checker/SKILL.md)** — Audit scientific claims, hedging, and terminology consistency.
- **[career-document-architect](skills/career-document-architect/SKILL.md)** — Develop research, teaching, diversity statements and CVs.

</details>

<details>
<summary><b>🏗️ Building & Shipping</b> — architecture, design, security, org, product delivery (21 skills)</summary>

### Architecture & product

- **[architecture-study](skills/architecture-study/SKILL.md)** — Coordinate one learning step, select methods and verify specialist findings.
- **[architecture-contracts](skills/architecture-contracts/SKILL.md)** — Recover the caller's obligations and draft an evidence-backed interface comment.
- **[architecture-redesign](skills/architecture-redesign/SKILL.md)** — Replay a requirement against alternative boundaries and look for a lost guarantee.
- **[architecture-views](skills/architecture-views/SKILL.md)** — Generate C4 views, illustrated routes, responsibility matrices and AI context from recorded milestones.
- **[architecture-history](skills/architecture-history/SKILL.md)** — Reconstruct a Git project from its earliest working version and resume from a local, revision-pinned store.
- **[adr-architecture](skills/adr-architecture/SKILL.md)** — Document architecture decisions with context, options, consequences.
- **[chain-spec-risk-metrics](skills/chain-spec-risk-metrics/SKILL.md)** — Chain spec → risk → success metrics for launches.
- **[roadmap-backcast](skills/roadmap-backcast/SKILL.md)** — Plan backward from deadline to identify critical path and feasibility.
- **[metrics-tree](skills/metrics-tree/SKILL.md)** — Decompose a North Star metric into sub-metrics and leading indicators.

### Design & information architecture

- **[information-architecture](skills/information-architecture/SKILL.md)** — Organize content via card sort, taxonomy, and tree testing.
- **[cognitive-design](skills/cognitive-design/SKILL.md)** — Ground design decisions in perception, memory, and Gestalt.
- **[visualization-design-grammar](skills/visualization-design-grammar/SKILL.md)** — Derive a display from the reader’s task and data. Compare design options before writing code.
- **[design-evaluation-audit](skills/design-evaluation-audit/SKILL.md)** — Audit existing designs against cognitive-alignment checklists.
- **[cognitive-fallacies-guard](skills/cognitive-fallacies-guard/SKILL.md)** — Detect chartjunk, misleading axes, and bias in visualizations.
- **[visual-storytelling-design](skills/visual-storytelling-design/SKILL.md)** — Turn data into narrative via annotation and scrollytelling.
- **[d3-visualization](skills/d3-visualization/SKILL.md)** — Build custom interactive charts, networks, and maps with D3.js.

### Security

- **[security-threat-model](skills/security-threat-model/SKILL.md)** — Apply STRIDE with trust boundaries and defense-in-depth.

### Org & facilitation

- **[facilitation-patterns](skills/facilitation-patterns/SKILL.md)** — Run productive meetings, workshops, and retros.
- **[negotiation-alignment-governance](skills/negotiation-alignment-governance/SKILL.md)** — Align stakeholders via RACI, BATNA, and conflict protocols.
- **[reviews-retros-reflection](skills/reviews-retros-reflection/SKILL.md)** — Run blameless retros with SMART actions (Start/Stop/Continue, Sailboat).
- **[stakeholders-org-design](skills/stakeholders-org-design/SKILL.md)** — Map stakeholders; design teams via Conway and Team Topologies.

</details>

<details>
<summary><b>📊 Data & ML</b> — data modeling, visualization, math intuition, GraphRAG, geometric deep learning (19 skills)</summary>

### Data modeling & visualization

- **[data-schema-knowledge-modeling](skills/data-schema-knowledge-modeling/SKILL.md)** — Model entities and relationships for DBs, graphs, ontologies.
- **[code-data-analysis-scaffolds](skills/code-data-analysis-scaffolds/SKILL.md)** — Generate code scaffolds for analysis across Python / R / SQL.
- **[visualization-choice-reporting](skills/visualization-choice-reporting/SKILL.md)** — Pick the right chart and narrate the insight to action.
- **[mapping-visualization-scaffolds](skills/mapping-visualization-scaffolds/SKILL.md)** — Map relationships with trees, networks, layers, swimlanes.

### Geometric deep learning

- **[symmetry-discovery-questionnaire](skills/symmetry-discovery-questionnaire/SKILL.md)** — Discover hidden data symmetries collaboratively.
- **[symmetry-group-identifier](skills/symmetry-group-identifier/SKILL.md)** — Map symmetries to cyclic, dihedral, SO(3), SE(3), E(3) groups.
- **[symmetry-validation-suite](skills/symmetry-validation-suite/SKILL.md)** — Empirically test invariance and equivariance claims.
- **[equivariant-architecture-designer](skills/equivariant-architecture-designer/SKILL.md)** — Design G-CNN, steerable, and e3nn architectures.
- **[model-equivariance-auditor](skills/model-equivariance-auditor/SKILL.md)** — Verify implemented models respect their intended symmetries.

### Math intuition

3Blue1Brown-style teaching moves for explaining vector / matrix / high-dim concepts geometrically. Powers the `math-intuition-coach` agent.

- **[concept-rediscovery-walk](skills/concept-rediscovery-walk/SKILL.md)** — Socratic walks that let learners invent eigenvectors, gradient, attention themselves.
- **[geometric-algebraic-bridge](skills/geometric-algebraic-bridge/SKILL.md)** — Dual-view exposition: geometric picture + algebraic formula + the one-sentence bridge.
- **[ml-primitive-decoder](skills/ml-primitive-decoder/SKILL.md)** — Decompose attention / layer norm / softmax / conv into LA primitives + ablation table.
- **[high-dim-intuition-rebuild](skills/high-dim-intuition-rebuild/SKILL.md)** — Repair misleading 3D intuition for high-dim spaces (concentration, manifold hypothesis).
- **[worked-example-walkthrough](skills/worked-example-walkthrough/SKILL.md)** — Numbered "frame" computation walkthroughs — text equivalent of a 3b1b animation.

### GraphRAG

- **[knowledge-graph-construction](skills/knowledge-graph-construction/SKILL.md)** — Design LPG / RDF knowledge graphs from unstructured data.
- **[embedding-fusion-strategy](skills/embedding-fusion-strategy/SKILL.md)** — Combine semantic and structural embeddings for retrieval.
- **[retrieval-search-orchestration](skills/retrieval-search-orchestration/SKILL.md)** — Design graph + vector retrieval pipelines with provenance.
- **[graphrag-system-design](skills/graphrag-system-design/SKILL.md)** — Architect end-to-end GraphRAG from pattern to deployment.
- **[graphrag-evaluation](skills/graphrag-evaluation/SKILL.md)** — Evaluate GraphRAG across KG quality, retrieval, hallucination.

</details>

<details>
<summary><b>💼 Domain Packs</b> — corporate finance, household finance, game theory, fantasy baseball, conference scheduling, specialized (77 skills)</summary>

### Corporate finance & valuation (19)

Distilled from Aswath Damodaran's corporate finance and valuation curriculum. The source material and the design record live in [`knowledge/`](knowledge/README.md): 6 playbooks, 362 concept notes, 23 reverse-engineered spreadsheet models, and notes on all 2,424 lecture pages. The ten
computation skills ship tested Python that runs on a bare interpreter — no third-party
packages — so the agents choose and defend inputs while scripts do the arithmetic.

**Computation** — each ships a script with a `selftest` subcommand:

- **[financial-statement-normalization](skills/financial-statement-normalization/SKILL.md)** — Capitalize R&D and leases, derive FCFF/FCFE, invested capital, normalized earnings.
- **[cost-of-capital-toolkit](skills/cost-of-capital-toolkit/SKILL.md)** — Riskfree rate, equity risk premium, bottom-up beta, synthetic ratings, WACC, optimal debt schedule.
- **[dcf-valuation-engine](skills/dcf-valuation-engine/SKILL.md)** — Driver-based forecast, terminal value, equity bridge, sensitivity, implied expectations.
- **[relative-valuation-toolkit](skills/relative-valuation-toolkit/SKILL.md)** — Multiples with consistency enforced, peer statistics, sector and market regressions.
- **[option-valuation-toolkit](skills/option-valuation-toolkit/SKILL.md)** — Black-Scholes, binomial trees, employee options with dilution, equity as a call.
- **[project-investment-analysis](skills/project-investment-analysis/SKILL.md)** — NPV, IRR with multiple-root detection, MIRR, equivalent annuities, EVA, synergy.
- **[payout-policy-analysis](skills/payout-policy-analysis/SKILL.md)** — FCFE against cash returned, the dividend matrix, payout sustainability.
- **[special-situation-models](skills/special-situation-models/SKILL.md)** — Distress, financial-service excess return, private company, cyclical, young firm.
- **[monte-carlo-valuation](skills/monte-carlo-valuation/SKILL.md)** — Distributional drivers, seeded simulation, percentile outputs.
- **[valuation-consistency-checks](skills/valuation-consistency-checks/SKILL.md)** — The cross-artifact gate: currency, growth caps, reinvestment, constraint enforcement.

**Method** — knowledge and procedure, no scripts:

- **[company-classification-routing](skills/company-classification-routing/SKILL.md)** — Route a company to the treatment its type allows; compile the hard constraints.
- **[narrative-to-numbers](skills/narrative-to-numbers/SKILL.md)** — Build the story, test it as possible/plausible/probable, map it to drivers.
- **[valuation-red-team](skills/valuation-red-team/SKILL.md)** — Attack a finished valuation: bias, the seven sins, implied expectations.
- **[financial-data-sourcing](skills/financial-data-sourcing/SKILL.md)** — Every input, its source, its units, and the fallback when it is missing.
- **[corporate-governance-analysis](skills/corporate-governance-analysis/SKILL.md)** — Who controls the company and whether management is accountable.
- **[debt-design](skills/debt-design/SKILL.md)** — Match debt to the assets it funds via duration and macro sensitivity.
- **[valuation-reporting](skills/valuation-reporting/SKILL.md)** — Assemble the deliverable a decision-maker actually reads.
- **[business-narrative-builder](skills/business-narrative-builder/SKILL.md)** — Link a company's story to valuation drivers (also used by `product-strategist`).
- **[financial-unit-economics](skills/financial-unit-economics/SKILL.md)** — Analyze CAC, LTV, contribution margin, cohort payback.

### Household finance (12)

PDF-driven personal-finance pipeline. Pairs with a companion orchestration runtime (inbox, archive, canonical JSON store, prompts, weekly static HTML dashboards). Powers the `household-cfo` agent and 8 specialists.

- **[pdf-statement-parser](skills/pdf-statement-parser/SKILL.md)** — Parse a single bank / brokerage / 401k / HSA / mortgage / tax PDF into normalized JSON with confidence.
- **[transaction-categorizer](skills/transaction-categorizer/SKILL.md)** — Rules-then-LLM categorization with merchant normalization and rule learning.
- **[transaction-deduplicator](skills/transaction-deduplicator/SKILL.md)** — Composite-key dedupe across overlapping statement imports; preserves legitimate same-day repeats.
- **[recurring-charge-detector](skills/recurring-charge-detector/SKILL.md)** — Cluster same-merchant charges by cadence; promote at ≥3 occurrences; track dormant.
- **[statement-reconciler](skills/statement-reconciler/SKILL.md)** — Verify opening + Σ = closing; diagnose sign flips, missing rows, double-counts.
- **[cash-flow-forecaster](skills/cash-flow-forecaster/SKILL.md)** — 60-day daily projection per cash account with trough confidence band.
- **[category-trend-analyzer](skills/category-trend-analyzer/SKILL.md)** — Current vs 6-month rolling vs YoY vs budget; outliers ranked by dollar impact.
- **[anomaly-fraud-scanner](skills/anomaly-fraud-scanner/SKILL.md)** — 5-rule fraud / anomaly scan with severity, evidence, recommended action.
- **[portfolio-drift-rebalancer](skills/portfolio-drift-rebalancer/SKILL.md)** — Aggregate allocation across taxable + 401k + HSA; tax-efficient rebalance proposal.
- **[tax-loss-harvest-scanner](skills/tax-loss-harvest-scanner/SKILL.md)** — TLH candidates with wash-sale guard across all household accounts including spousal.
- **[hsa-receipt-vault](skills/hsa-receipt-vault/SKILL.md)** — Track HSA-qualified out-of-pocket expenses for deferred tax-free reimbursement.
- **[household-finance-dashboard-builder](skills/household-finance-dashboard-builder/SKILL.md)** — Single self-contained static HTML dashboard from the JSON store.

### Game theory & strategic competition (8)

Domain-neutral primitives — portable across fantasy sports, poker, auctions, M&A.

- **[auction-first-price-shading](skills/auction-first-price-shading/SKILL.md)** — Optimal shaded bid for sealed first-price auctions.
- **[auction-winners-curse-haircut](skills/auction-winners-curse-haircut/SKILL.md)** — Bayesian haircut for common-value auctions.
- **[adverse-selection-prior](skills/adverse-selection-prior/SKILL.md)** — Prior that an offered trade is +EV given they proposed it.
- **[variance-strategy-selector](skills/variance-strategy-selector/SKILL.md)** — Pick variance-seeking or minimizing posture by win probability.
- **[opponent-archetype-classifier](skills/opponent-archetype-classifier/SKILL.md)** — Bayesian archetype inference from observed behavior.
- **[matchup-win-probability-sim](skills/matchup-win-probability-sim/SKILL.md)** — P(win K of N cats) via Monte-Carlo or Poisson-binomial.
- **[category-allocation-best-response](skills/category-allocation-best-response/SKILL.md)** — Push / concede / contest allocation for H2H Categories.
- **[market-mechanics-betting](skills/market-mechanics-betting/SKILL.md)** — Turn beliefs into bets: Kelly sizing, Brier optimization.

### Yahoo Fantasy Baseball (14)

Baseball-specific skills for a H2H Categories league. Pairs with a companion runtime workspace (league state, signals, decision trackers, daily briefs).

- **[mlb-league-state-reader](skills/mlb-league-state-reader/SKILL.md)** — Parse Yahoo league state via Claude-in-Chrome.
- **[mlb-player-analyzer](skills/mlb-player-analyzer/SKILL.md)** — Deep-dive a player across FanGraphs, Savant, RotoWire.
- **[mlb-matchup-analyzer](skills/mlb-matchup-analyzer/SKILL.md)** — Grade a single game for fantasy impact (park, weather, SP).
- **[mlb-category-state-analyzer](skills/mlb-category-state-analyzer/SKILL.md)** — Compute weekly cat state across all 10 categories.
- **[mlb-regression-flagger](skills/mlb-regression-flagger/SKILL.md)** — Flag buy-low / sell-high via xwOBA / FIP vs surface stats.
- **[mlb-two-start-scout](skills/mlb-two-start-scout/SKILL.md)** — Find two-start SPs and grade for QS scoring.
- **[mlb-closer-tracker](skills/mlb-closer-tracker/SKILL.md)** — Track closer roles and handcuffs across all 30 teams.
- **[mlb-faab-sizer](skills/mlb-faab-sizer/SKILL.md)** — Size FAAB bids; delegates to auction skills for shading.
- **[mlb-trade-evaluator](skills/mlb-trade-evaluator/SKILL.md)** — Score a trade across all 10 cats with adverse-selection prior.
- **[mlb-playoff-scheduler](skills/mlb-playoff-scheduler/SKILL.md)** — Count games and grade matchups for weeks 21–23.
- **[mlb-opponent-profiler](skills/mlb-opponent-profiler/SKILL.md)** — Weekly archetype refresh for the 11 league opponents.
- **[mlb-signal-emitter](skills/mlb-signal-emitter/SKILL.md)** — Validate and persist signals with schema enforcement.
- **[mlb-decision-logger](skills/mlb-decision-logger/SKILL.md)** — Append structured decision entries; run Monday calibration.
- **[mlb-beginner-translator](skills/mlb-beginner-translator/SKILL.md)** — Wrap jargon in plain English with inline translations.

### FIFA World Cup Fantasy (16)

Skills for the evolutionary World Cup fantasy backroom. Pairs with a companion runtime workspace (tournament state, signals, generations, decision boards).

- **[wc-player-ev](skills/wc-player-ev/SKILL.md)** — Per-player per-round xEV: minutes cliff, fixture-scaled npxG/xA, pen/set-piece premium.
- **[wc-clean-sheet-model](skills/wc-clean-sheet-model/SKILL.md)** — Clean-sheet probability + the stack-correlation bonus for defensive blocks.
- **[wc-captain-ladder](skills/wc-captain-ladder/SKILL.md)** — Rolling-captaincy EV: optimal armband switching across staggered kickoffs.
- **[wc-fixture-progression](skills/wc-fixture-progression/SKILL.md)** — Two-way fixture difficulty, progression odds (incl. 2026 best-thirds), mismatches, swings.
- **[wc-ownership-meta](skills/wc-ownership-meta/SKILL.md)** — Effective ownership, template vs differential, rank-leverage under protect/gain.
- **[wc-matchday-timing](skills/wc-matchday-timing/SKILL.md)** — Kickoff spread, bench order by kickoff, manual-sub triggers, MD3 simultaneity guard.
- **[wc-transfer-planner](skills/wc-transfer-planner/SKILL.md)** — Free-transfer ROI, forced elimination swaps, Wildcard-rebuild threshold.
- **[wc-chip-timing](skills/wc-chip-timing/SKILL.md)** — Per-chip leverage by round; earmarks, triggers, the never-hoard-to-the-semis clock.
- **[wc-fitness-eval](skills/wc-fitness-eval/SKILL.md)** — Risk-adjusted, rank-relative fitness with full decomposition + Goodhart guard.
- **[wc-building-block-crossover](skills/wc-building-block-crossover/SKILL.md)** — Recombine squads at building-block boundaries with a feasibility repair operator.
- **[wc-archetype-mutation](skills/wc-archetype-mutation/SKILL.md)** — Bounded, feasibility-preserving perturbations on offspring candidates.
- **[wc-population-diversity](skills/wc-population-diversity/SKILL.md)** — Anti-inbreeding guard: collapse metrics, wider-kernel re-seed, selection-pressure tuning.
- **[wc-decision-board](skills/wc-decision-board/SKILL.md)** — Render the advisory decision board: 2–4 options, decomposition, dissent, your-call.
- **[wc-tournament-state](skills/wc-tournament-state/SKILL.md)** — The tournament state machine: phase, budget, nation cap, chips, elimination horizons.
- **[wc-decision-logger](skills/wc-decision-logger/SKILL.md)** — Log the option set + pick + reasoning; archive generations; update scoreboards.
- **[wc-signal-emitter](skills/wc-signal-emitter/SKILL.md)** — Validate and persist signals with schema, range, and citation enforcement.

### Conference scheduling (6)

Reusable, conference-agnostic pipeline for building a personalized conference schedule. The six-agent toolkit pairs with a per-conference workflow folder (config, data-flow handoff dirs, state machine, runbook). Built around explicit per-stage uncertainty: confidence travels with the data and the system surfaces the decisions only the attendee can make.

Launch the director as the main session in that workspace with `claude --agent thinking-frameworks-skills:conf-director` for the plugin, or `claude --agent conf-director` for manual installation. It delegates ingestion, clustering, and scheduling, and conducts the preference interview itself using preloaded skills. It waits for real answers before passing the completed profile to the scheduler. An @-mention or foreground subagent is not a main-session handoff.

For a standalone interview, launch `claude --agent thinking-frameworks-skills:conf-preference-elicitor` (or `claude --agent conf-preference-elicitor` manually). Supply the event, cluster, affinity, config, and profile-output paths; the director can later verify that profile and resume scheduling. Neither entry point commits a schedule or exports to a calendar automatically.

- **[conf-program-extraction](skills/conf-program-extraction/SKILL.md)** — Parse any conference program into normalized event records with per-field confidence and independent axes (topic, depth, format, prereqs, recorded, capacity).
- **[conf-abstract-enrichment](skills/conf-abstract-enrichment/SKILL.md)** — Thicken thin / missing abstracts via targeted web search, gated, with provenance and confidence on every recovered claim.
- **[conf-theme-clustering](skills/conf-theme-clustering/SKILL.md)** — Embed-then-label clustering into 6–8 coarse themes + an outlier bucket + soft multi-membership affinities (+ `cluster.py`, with an LLM-reasoned fallback).
- **[conf-preference-elicitation](skills/conf-preference-elicitation/SKILL.md)** — A few grounded, choice-based questions over a preference region; information-gain question selection, explore/exploit, and mandatory outlier probes against selection bias.
- **[conf-schedule-optimization](skills/conf-schedule-optimization/SKILL.md)** — Constraint optimization under user-owned weights (interest / breadth / pacing / serendipity); protects contiguous free time and surfaces unbreakable conflicts (+ `schedule.py`).
- **[conf-pipeline-orchestration](skills/conf-pipeline-orchestration/SKILL.md)** — The staged-pipeline orchestration discipline: confidence propagation, structured artifact contracts, invariant-guard, the diversity floor, concentrated hardening, and the Goodhart caution.

### Specialized & meta (2)

- **[chef-assistant](skills/chef-assistant/SKILL.md)** — Cook via technique, food science, flavor architecture.
- **[skill-creator](skills/skill-creator/SKILL.md)** — Turn a PDF / paper / methodology into a reusable skill.

</details>

<details>
<summary><b>📰 Substack Growth</b> — 9-agent team for growing "From First Principles / The Thinker's Notebook" (68 skills)</summary>

Pairs with a companion working folder (inbox, corpus, shared-context, ops). Voice-profile, section-map, per-section visual identities, analogy catalog, topic ledger all live there.

### Librarian (8) — corpus ingest + index

- **[ingest-inbox-item](skills/ingest-inbox-item/SKILL.md)** — Orchestrate per-file ingest: normalize → tag → score → dedupe → write seed.
- **[normalize-format](skills/normalize-format/SKILL.md)** — Convert markdown / Claude exports / transcripts / Readwise into canonical seed bodies.
- **[tag-by-topic](skills/tag-by-topic/SKILL.md)** — Assign 1-4 topic tags from controlled vocabulary; log pending tags.
- **[score-intuition-density](skills/score-intuition-density/SKILL.md)** — Compute 0-10 density from 8 explicit signals (analogy, concrete example, counterfactual, etc.).
- **[dedupe-against-corpus](skills/dedupe-against-corpus/SKILL.md)** — Exact fingerprint + near-match Jaccard; link rather than merge.
- **[search-corpus](skills/search-corpus/SKILL.md)** — "What have I already thought about X?" — ranked matches with excerpts.
- **[update-topic-ledger](skills/update-topic-ledger/SKILL.md)** — Maintain counts, last_touched, hot/warm/cold, top_seeds per topic.
- **[sweep-stale-seeds](skills/sweep-stale-seeds/SKILL.md)** — Flag seeds >30d old with no links; recommend keep/promote/kill.

### Intuition Builder (7) — 5 framings per topic

- **[generate-analogy-set](skills/generate-analogy-set/SKILL.md)** — 5 framings: everyday / physical / contrarian / historical / counterfactual.
- **[check-analogy-novelty](skills/check-analogy-novelty/SKILL.md)** — Cross-check against analogy-catalog; flag reuse.
- **[stress-test-analogy](skills/stress-test-analogy/SKILL.md)** — Find the boundary where each analogy breaks; propose a fold.
- **[map-analogy-to-concept](skills/map-analogy-to-concept/SKILL.md)** — Component-by-component source → target mapping (Gentner structure-mapping).
- **[propose-counterfactual](skills/propose-counterfactual/SKILL.md)** — "What if this weren't here?" — reveal function via subtraction.
- **[update-analogy-catalog](skills/update-analogy-catalog/SKILL.md)** — Append entry on publish; track freshness.
- **[voice-fitness-check](skills/voice-fitness-check/SKILL.md)** — Rank framings by voice-profile analogy-direction priority (biology > organizational > sports).

### Editor (10) — voice + structural review gate

- **[structural-review](skills/structural-review/SKILL.md)** — Macro-structure: argument flow, pivot, signposting, outline.
- **[voice-check](skills/voice-check/SKILL.md)** — Phrase-by-phrase against voice-profile don't-list.
- **[hedge-detector](skills/hedge-detector/SKILL.md)** — Precision hedge (keep) vs epistemic-weakness (commit or specific).
- **[slop-detector](skills/slop-detector/SKILL.md)** — 10 signatures of AI-generated explainer slop.
- **[opener-critique](skills/opener-critique/SKILL.md)** — Confession / reframe / admission pass; news-hook / generic-opener fail.
- **[closer-critique](skills/closer-critique/SKILL.md)** — Bolded maxim / scoreboard check for series posts.
- **[analogy-weight-check](skills/analogy-weight-check/SKILL.md)** — Mechanical-weight test; flag decorative and wrong-domain analogies.
- **[paragraph-rhythm-check](skills/paragraph-rhythm-check/SKILL.md)** — Long/short mix, pivot paragraph, no walls.
- **[citation-form-check](skills/citation-form-check/SKILL.md)** — Papers cited with Author, Institution, Year inline.
- **[section-break-check](skills/section-break-check/SKILL.md)** — Asterisks for essays vs H2 for methodology; no mixing.

### Distribution Translator (7) — platform-native rewrites

- **[extract-thread-spine](skills/extract-thread-spine/SKILL.md)** — 5-7 point argument backbone with translatability scoring.
- **[hook-generator](skills/hook-generator/SKILL.md)** — Platform-specific first-line hook candidates.
- **[substack-note-rewrite](skills/substack-note-rewrite/SKILL.md)** — 60-180 word Note; bolded maxim closer; single link.
- **[x-thread-rewrite](skills/x-thread-rewrite/SKILL.md)** — Short / medium / long variants; ≤12 tweets; no numbering by default.
- **[linkedin-post-rewrite](skills/linkedin-post-rewrite/SKILL.md)** — 900-2500 chars; 210-char fold hook; 0-2 niche hashtags.
- **[cross-poster-blurb](skills/cross-poster-blurb/SKILL.md)** — 60-140 word third-person blurb for Substack cross-post feature.
- **[platform-voice-check](skills/platform-voice-check/SKILL.md)** — Voice audit gate with loop-back on FAIL.

### Growth Analyst (8) — weekly Substack stats

- **[fetch-substack-stats](skills/fetch-substack-stats/SKILL.md)** — **Primary path.** Pull stats from the Substack dashboard via Claude-in-Chrome browser automation.
- **[ingest-substack-csv](skills/ingest-substack-csv/SKILL.md)** — **Fallback path.** Load + validate manual CSV; halt on schema drift.
- **[compute-baseline](skills/compute-baseline/SKILL.md)** — Rolling 4-week median + trimmed median + IQR z-scores.
- **[attribute-performance](skills/attribute-performance/SKILL.md)** — Plain-English outlier attribution with calibrated confidence.
- **[per-section-tracking](skills/per-section-tracking/SKILL.md)** — Per-section aggregates + prune candidates for Curator.
- **[fetch-public-page-stats](skills/fetch-public-page-stats/SKILL.md)** — WebFetch supplement for stale CSV data.
- **[write-weekly-report](skills/write-weekly-report/SKILL.md)** — Compose 400-800 word report; hard word cap.
- **[update-audience-notes](skills/update-audience-notes/SKILL.md)** — Append confidence ≥ medium observations.

### Trend Scout (6) — weekly ML/systems signal digest

- **[fetch-watchlist-sources](skills/fetch-watchlist-sources/SKILL.md)** — Pull 7-day updates from 30-50 intuition-first sources.
- **[summarize-signal](skills/summarize-signal/SKILL.md)** — "Teaches X" summary; mechanism / empirical / tool / opinion / announcement / benchmark.
- **[cross-ref-topic-ledger](skills/cross-ref-topic-ledger/SKILL.md)** — NEW / OVERLAPS seed|draft|published; reinforcement angle.
- **[rank-by-user-fit](skills/rank-by-user-fit/SKILL.md)** — Weighted-sum scoring; top 10 keeps + explicit drops.
- **[write-weekly-digest](skills/write-weekly-digest/SKILL.md)** — Compose Friday digest; Saturday-morning readable.
- **[update-watchlist](skills/update-watchlist/SKILL.md)** — Monthly: propose adds/removes via diff; writer approves.

### Technical Reviewer (6) — pre-publish claim check

- **[claim-extractor](skills/claim-extractor/SKILL.md)** — Extract atomic technical claims from prose.
- **[classify-claim](skills/classify-claim/SKILL.md)** — simplified-correct / simplified-boundary / wrong / contested / overclaim.
- **[cross-reference-claim](skills/cross-reference-claim/SKILL.md)** — Find primary source (arXiv, RFC, textbook); never blog posts.
- **[flag-boundary-break](skills/flag-boundary-break/SKILL.md)** — Fold suggestion for simplified-boundary as teaching moment.
- **[write-review-artifact](skills/write-review-artifact/SKILL.md)** — Compose go / go-with-hedges / no-go review.
- **[glossary-alignment-check](skills/glossary-alignment-check/SKILL.md)** — Writer's definitions vs field-standard.

### Curator (9) — section-map maintainer, active + reactive

- **[check-corpus-readiness](skills/check-corpus-readiness/SKILL.md)** — 28-day + 4-post cadence gate.
- **[cluster-corpus-by-theme](skills/cluster-corpus-by-theme/SKILL.md)** — Axial coding; Braun & Clarke thematic analysis over published corpus.
- **[propose-section](skills/propose-section/SKILL.md)** — Cluster → named section proposal with fit-confidence.
- **[write-section-promise](skills/write-section-promise/SKILL.md)** — One-sentence promise; specific, testable, non-overlapping, voiced.
- **[audit-drift](skills/audit-drift/SKILL.md)** — Flag posts no longer fitting their section's promise.
- **[recommend-prune](skills/recommend-prune/SKILL.md)** — Retire / merge / reassign with reasons-to-reject.
- **[update-section-map](skills/update-section-map/SKILL.md)** — Atomic write of section-map.md with snapshot backup.
- **[classify-post-to-section](skills/classify-post-to-section/SKILL.md)** — Assign a draft or published post to the best-fitting section.
- **[derive-section-voice-overlay](skills/derive-section-voice-overlay/SKILL.md)** — Propose a per-section voice delta after ≥3 posts; activate only after writer approval.

### Growth Strategist (7) — quarterly zoomout

- **[quarterly-zoomout](skills/quarterly-zoomout/SKILL.md)** — 400-700 word narrative synthesizing 13 weeks of data.
- **[answer-uncomfortable-question](skills/answer-uncomfortable-question/SKILL.md)** — Evidence + reasoning + downside triad per question.
- **[section-portfolio-assessment](skills/section-portfolio-assessment/SKILL.md)** — Healthy / drifting / candidate-for-prune per section.
- **[product-hiding-scan](skills/product-hiding-scan/SKILL.md)** — Course / book / cohort / consulting candidates from the corpus.
- **[paid-tier-readiness-check](skills/paid-tier-readiness-check/SKILL.md)** — Four gates: scale / engagement / section candidate / writer capacity.
- **[goal-reset-proposal](skills/goal-reset-proposal/SKILL.md)** — Propose diff to goals.md; writer applies manually.
- **[identify-kill-list](skills/identify-kill-list/SKILL.md)** — Max 4 items; easiest kills first.

</details>

<details>
<summary><b>📚 Learning Studio</b> — experiential study + learning-in-public writing for ML-driven crop genetics (7 skills)</summary>

Pairs with a companion learning vault (Kolb curriculum, Zettelkasten evergreen notes, dictation-to-publish writing studio, GitHub Pages site). Powers the 9 `biostat-*` agents.

- **[experiential-kolb-teaching](skills/experiential-kolb-teaching/SKILL.md)** — Run a learning module as a Kolb cycle; withhold the explanation, draw the claim out, route it to an evergreen note.
- **[mastery-assessment](skills/mastery-assessment/SKILL.md)** — Bloom-tagged closed-book probing + Dreyfus mastery bands + expanding-interval spaced repetition.
- **[zettel-note](skills/zettel-note/SKILL.md)** — Write atomic declarative-claim vault notes with piped links and search-before-create dedup.
- **[learning-in-public-voice](skills/learning-in-public-voice/SKILL.md)** — House style for learning-in-public essays; defers to the writer's own voice-profile.md.
- **[advisory-edit](skills/advisory-edit/SKILL.md)** — Strict advisory-only editing: direct structure, flag grammar, suggest language; never rewrite unless told.
- **[spoken-draft-cleanup](skills/spoken-draft-cleanup/SKILL.md)** — Turn a dictation transcript into a clean draft with the voice preserved; mechanical-only, flag don't fix.
- **[genomics-viz](skills/genomics-viz/SKILL.md)** — Build interactive D3 genetics visualizations (HWE, drift, LD, GxE, prediction accuracy) with visual-storytelling.

</details>

---

## Installation

### Option 1 — Plugin (recommended)

Run these commands inside Claude Code:

```
/plugin marketplace add lyndonkl/claude
/plugin install thinking-frameworks-skills@thinking-frameworks-marketplace
```

The plugin contains all 283 skills and 89 agents. Select the installation scope when prompted: user for all your projects, project to share the enablement setting with collaborators, or local for just you in this project. Each collaborator still installs the plugin on their own machine. Start a fresh Claude Code session after installation and use the examples below.

`thinking-frameworks-marketplace` identifies the catalog used for installation. `thinking-frameworks-skills` is the plugin name used in skill commands and agent names. See Claude's [plugin installation guide](https://code.claude.com/docs/en/plugins/install).

<details>
<summary><b>Option 2 — Manual install</b></summary>

Clone the repository in your terminal, then copy both skills and agents into your personal Claude Code directories:

```bash
git clone https://github.com/lyndonkl/claude.git
cd claude
```

**macOS / Linux:**

```bash
mkdir -p "$HOME/.claude/skills" "$HOME/.claude/agents"
cp -R skills/. "$HOME/.claude/skills/"
cp agents/*.md "$HOME/.claude/agents/"
```

**Windows PowerShell:**

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.claude\agents" | Out-Null
Copy-Item -Path .\skills\* -Destination "$env:USERPROFILE\.claude\skills" -Recurse -Force
Copy-Item -Path .\agents\*.md -Destination "$env:USERPROFILE\.claude\agents" -Force
```

These commands copy supporting resources with each skill and replace files with matching names. The personal directories make the skills and agents available across your projects. Start a fresh Claude Code session after copying. For project-only installation, use `.claude/skills/` and `.claude/agents/` inside the target project instead. See Claude's [skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load) and [agent scopes](https://code.claude.com/docs/en/sub-agents#choose-the-subagent-scope).

</details>

---

## Using skills and agents

The commands in this section are for Claude Code. For Codex, use the
[native agent guide](docs/codex-agents.md); installing the skills plugin alone
does not install the TOML agent definitions.

For visualization coaching in either app, try “Use the `cognitive-design-architect` subagent. My table has branch names and their ranks. Help me decide how to show the size of the lead. Give me one hint before suggesting a chart.” The architect uses [visualization-design-grammar](skills/visualization-design-grammar/SKILL.md) to reason about what the data supports. Ask for a [worked comparison](skills/visualization-design-grammar/references/encoding.md) or bring a chart for critique. If the design is settled, ask directly for the D3 code.

For practice in either app, try “Use `abstraction-coach`. Give me a puzzle from the [print room](skills/abstraction-learning/resources/cases.md). Ask one question and let me figure out the pattern.” Bring your own records if you prefer. After a first guess, try “What else could explain those same facts?” or “Give me a case from another field.” Ask for a worked answer whenever you want one. Leave the exchange in the main chat when a delegated agent needs your reply.

The coach uses [ladder-of-abstraction](skills/ladder-of-abstraction/SKILL.md) to test the relationship and [abstraction-learning](skills/abstraction-learning/SKILL.md) to guide practice. Use either skill directly for its part of the task.

For writing in either app, start with **`writing-assistant`**. Try “Coaching only. Help me decide whose experience to follow. Ask one question at a time.” Later, ask “What am I missing?” or “Show me the checklist.” The [21 checks](skills/writing-checklist/resources/checklist.md) cover ideas through revision, including chapters 1–13 of *Storycraft*. Only the relevant checks apply.

For stories, the first planning step is a [working theme statement](docs/writing-assistant-workflow.md#theme-in-either-app). You can start with one observation. The assistant uses the theme to weigh choices about people, conflict, plot turns and the ending. You decide what fits.

Bring [field notes or an interview](docs/writing-assistant-workflow.md#reporting-in-either-app) to the same assistant. It can help you separate what you witnessed from what you inferred and keep track of the question that could change your story.

For [short and long stories](docs/writing-assistant-workflow.md#short-and-long-stories-in-either-app), try “I have 750 words. Which moment deserves a full scene, and what would I lose by summarizing the rest?” The assistant can keep a plan alongside the original outline and revisit it as your reporting grows.

For [explanatory narratives](docs/writing-assistant-workflow.md#explanatory-narratives-in-either-app), try “My reader already knows the book arrived. How do I show why it was still unavailable after sorting?” The assistant can follow one copy across desks, find where a reader needs an explanation and check the return to action.

For [other narratives](docs/writing-assistant-workflow.md#other-narratives-in-either-app), try “Can a column open and close at the same repair table?” Explore [seven treatments of one moment](skills/story-discovery/resources/other-narrative-examples.md) or [see how the thirteen chapters fit the story map](skills/writing-checklist/resources/story-model.md).

To switch to editing, be explicit. Try “End coaching only. Edit just the second paragraph here in chat.” For a final review, end coaching only and supply the current complete draft. The [writing guide](docs/writing-assistant-workflow.md) explains how to resume and when a separate reviewer helps.

For voice and style, try “I approved the decision I’m writing about. When does the reader need to know that?” No draft or voice profile is needed. The [worked examples](skills/narrative-voice-and-style/resources/voice-examples.md) compare how authors handle involvement, tone and metaphor.

For a scene, try “What would readers miss if I summarized this moment?” For new and existing stories, the assistant maintains a [local story map](docs/writing-assistant-workflow.md#local-story-maps) under `struct/` by default, even in coaching only. Either app can resume in the same workspace. Say “review only” to leave files unchanged or “no map” to skip the map entirely.

For character, try “I keep calling my team lead generous. What should I look for in my notes?” The assistant can help you weigh an incident and what readers might infer from it.

Describe your task and Claude can select a skill or delegate to an agent. To select one explicitly, use the name for your installation method:

| Action | Plugin installation | Manual installation |
|---|---|---|
| Run a skill in Claude Code | `/thinking-frameworks-skills:decision-matrix` | `/decision-matrix` |
| Delegate a task in Claude Code | `@agent-thinking-frameworks-skills:writing-assistant Help revise this draft` | `@agent-writing-assistant Help revise this draft` |
| Start a session as an agent, from your terminal | `claude --agent thinking-frameworks-skills:writing-assistant` | `claude --agent writing-assistant` |

Replace `decision-matrix` or `writing-assistant` with another name from the catalog. Type `/` to find skills, or `@` and select an agent from the picker. In a plugin install, look for the `thinking-frameworks-skills:` prefix. Claude documents [plugin component names](https://code.claude.com/docs/en/plugins/components) and [explicit agent invocation](https://code.claude.com/docs/en/sub-agents#invoke-subagents-explicitly).

To study Git history in Claude Code, launch `claude --agent thinking-frameworks-skills:architecture-guide` with the plugin. In Codex, install the [separate native agents](.codex/agents/) and start with `$architecture-study` in the main chat. Try “Start at the first working feature. Use the cartographer and reviewer. Save a private study and show me what one caller needs to know.” The [walkthrough](docs/architecture-workflow.md) covers both installations, permissions and resuming a study.

For valuation and World Cup orchestration, launch the coordinator as the main session before providing the task. See the [launch guide](docs/orchestrator-launches.md) for plugin/manual commands, worker names, and workspace prerequisites. An @-mention delegates a task; it does not transfer the main-session role.

The writing assistant starts with the checklist, reader guidance and revision in Claude Code. It loads additional methods when needed. Codex reads the selected methods from its enabled skills. See the [writing workflow and execution checks](docs/writing-assistant-workflow.md) for examples of each path and the analysis files produced during revision.

The scientific writing editor follows the same loading pattern, preserves supplied evidence, and reports checks it could not perform. See its [workflow and acceptance scenarios](docs/scientific-writing-workflow.md).

Typical requests and their catalog entry points:

```
"Help me decide between three options..."      → decision-matrix
"I need to run user interviews..."              → discovery-interviews-surveys
"Value this company for acquisition..."         → valuation-orchestrator (agent)
"What should I stream at pitcher this week?"    → mlb-streaming-strategist (agent)
"My chicken keeps coming out dry..."            → chef-assistant
```

<details>
<summary><b>Skill anatomy</b> — how each skill is structured</summary>

A skill starts with `SKILL.md`. Add supporting files when the workflow needs them; their names and layout depend on the skill. This is a common layout in this repository:

```
skill-name/
├── SKILL.md                          # Required entry point
│   ├── YAML metadata with triggers
│   ├── When to use + guardrails
│   ├── Workflow checklist
│   └── Links to supporting files
└── resources/                       # Optional; include only useful files
    ├── template.md                   # Reusable output structure
    ├── methodology.md                # Detailed reference material
    ├── examples/                     # Worked examples
    ├── tool.py                       # Executable helper, when needed
    └── evaluators/
        └── rubric_[skill].json       # Evaluation criteria, when provided
```

For example, [`claim-extractor`](skills/claim-extractor/SKILL.md) needs only its entry point, [`decision-matrix`](skills/decision-matrix/SKILL.md) includes a template, methodology, and rubric, and [`conf-schedule-optimization`](skills/conf-schedule-optimization/SKILL.md) includes an executable helper.

Keep essential instructions in `SKILL.md` and link to supporting material with guidance on when to read or run it. Aim for a `SKILL.md` body under 500 lines and move detailed reference material into separate files, following Claude's [supporting-file guidance](https://code.claude.com/docs/en/skills#add-supporting-files).

</details>

---

## Setup and maintenance guides

| Area | Guides |
|---|---|
| Codex agents | [Installation, usage, and runtime differences](docs/codex-agents.md) |
| Workspace setup | [Biostat](docs/biostat-workspace.md), [Substack](docs/substack-workspace.md), [MLB](docs/mlb-workspace.md), [World Cup](docs/world-cup-workspace.md) |
| Workflow examples | [Architecture studies](docs/architecture-workflow.md), [Coordinator launches](docs/orchestrator-launches.md), [literature research](docs/literature-workflow.md), [writing](docs/writing-assistant-workflow.md), [scientific editing](docs/scientific-writing-workflow.md) |
| Script setup | [Dependencies](docs/runtime-dependencies.md), [portable script calls](docs/portable-skill-scripts.md), [finance agent paths](docs/finance-script-paths.md) |
| Maintenance | [Finance selftests](docs/finance-selftests.md), [finance data vintages](docs/finance-data-maintenance.md), [knowledge tools](knowledge/tools/README.md), [context measurements](docs/context-footprint.md) |

## Contributing

Fork, branch, and submit a PR. For skill changes:

- Keep the frontmatter name consistent with the skill folder, and describe both what the skill does and when to use it.
- Keep the entry point concise, using the under-500-line body target above. Include supporting files that the workflow uses and link them from `SKILL.md`.
- Document required tools, packages, inputs, and configuration, including what happens when they are unavailable.
- Run the repository checks below for agent/skill metadata, preload references, and links. Validate plugin packaging separately with `claude plugin validate --strict .claude-plugin/plugin.json` and `claude plugin validate --strict .claude-plugin/marketplace.json`. Exercise representative scenarios and report the checks actually run. Where a rubric is provided, self-assess against it (target ≥ 3.5).

Use Claude's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) for progressive disclosure and evaluation guidance. A rubric score complements scenario checks; it does not establish that the workflow has been tested.

For behavior changes, use synthetic inputs in a scratch workspace. Check a successful task, a missing required input or denied tool, and an unrelated request. Inspect actual skill/resource reads, delegation results, and saved artifacts; record the Claude version, installation mode, trace, and any unrun checks. Local Python and CLI validation do not establish live model behavior.

Run the repository checks with Python 3.12 and Git (no Claude account required):

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements-validation.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_repository.py
```

On Windows, create the environment with `py -3.12 -m venv .venv` and use `.venv\Scripts\python.exe` for the remaining commands. Checks read the working-tree contents of tracked files; stage new files with `git add` so they are included.

CI runs the same checks on PRs and pushes to `main`. The validator checks YAML metadata, agent skill preloads, plugin JSON syntax, relative Markdown links/images, and retired readability assets/references. Explicit names/descriptions and names matching their paths are repository conventions; this is not a complete Claude schema validator. Unknown metadata fields remain allowed. Link checks ignore code examples, external URLs, anchors, raw HTML links, and absolute/home-directory paths. The three exact file/target exceptions in [the exception list](scripts/validation-link-exceptions.json) cover intentional placeholders and external-workspace inputs; unused exceptions fail validation. These checks complement Claude's validator and workflow scenarios.

## Resources

- [Claude Code docs](https://docs.claude.com/en/docs/claude-code/)

## License

Original code, agent and skill definitions, and documentation are licensed under the [MIT License](LICENSE). Third-party material remains subject to its applicable terms. See the [attribution inventory](docs/attribution-inventory.md) for the license scope and outstanding source-specific rights reviews; attribution alone does not establish permission to reuse source material.

## Acknowledgments

Skills draw on established frameworks and practitioners:

- **Visualization:** Tamara Munzner, [*Visualization Analysis and Design*](https://www.cs.ubc.ca/~tmm/vadbook/). The [case studies](skills/visualization-design-grammar/references/cases.md) pair published systems with original practice exercises.
- **Thinking:** Bayesian reasoning, causal inference, dialectics, first principles
- **Research:** Jobs-to-be-done (Christensen), design of experiments (Box, Taguchi), user research (Torres, Ulwick)
- **Decision-making:** Multi-criteria analysis, expected value, risk analysis
- **Corporate finance:** Damodaran's valuation curriculum
- **Writing:** Narrative nonfiction (Jack Hart, [*Storycraft*](https://press.uchicago.edu/books/hart/)), story structure (McKee, McPhee), clarity (Zinsser, Pinker, King), SUCCESs (Heath)
- **Culinary:** Technique (Pépin, Child, López-Alt), food science (McGee, Sharma), cultural cooking (Bourdain, Chang, Ottolenghi)
