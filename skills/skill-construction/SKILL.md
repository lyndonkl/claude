---
name: skill-construction
description: Methodology for building a properly structured Claude Code skill (SKILL.md + optional resources + evaluation rubric) from extracted components. Assesses complexity (Level 1 simple - SKILL.md and rubric; Level 2 moderate - SKILL.md plus 1-3 resources; Level 3 complex - SKILL.md plus 4-8 resources), plans the resource grouping, drafts SKILL.md following Anthropic's authoring best practices (concise frontmatter with what + when triggers, body under 500 lines, progressive disclosure to resource files one level deep, workflow checklists), and constructs an evaluation rubric. Use when extracted components and a synthesis verdict are in hand and the next step is to materialize them as a skill. Trigger keywords - construct skill, build SKILL.md, skill construction, skill scaffolding, generate skill files.
---

# skill-construction

Builds a Claude Code skill (the `SKILL.md` file plus any resource files and the evaluation rubric) from a structured set of extracted components and a synthesis verdict. The penultimate step in the skill-creator workflow.

The skill is invoked by the calling agent (typically the `skill-creator` agent) once `synthesis-application` has produced a GO or GO_WITH_GAPS verdict on the extracted components. NO_GO sends the agent back upstream unless the operator explicitly authorized construction despite that verdict. Carry that decision and its scope as a separate override; the original verdict stays NO_GO.

## Workflow

```
- [ ] Step 1: Assess complexity level (1-3) from extracted content volume
- [ ] Step 2: Plan resource files (or decide SKILL.md alone is enough)
- [ ] Step 3: Draft SKILL.md frontmatter (name and description, with triggers inside description)
- [ ] Step 4: Draft SKILL.md body (workflow checklist, key patterns, guardrails)
- [ ] Step 5: Draft only needed resource files, with focused topics and usable navigation
- [ ] Step 6: Construct a task-specific evaluation rubric (1-5 scale)
- [ ] Step 7: Output the constructed skill files
```

## Inputs

- `extracted_components`: structured terms / propositions / arguments / solutions from `component-extraction`
- `synthesis_output`: the unchanged GO / GO_WITH_GAPS / NO_GO verdict from `synthesis-application` plus its gap-fill recommendations
- `gate_decision`: for GO_WITH_GAPS, the caller’s recorded operator decision to carry the gaps forward; for NO_GO, an explicit operator override with the permitted scope and acknowledged gaps. Missing authorization returns the blocked gate to the caller; do not infer it.
- `target_dir`: where the skill should be written (typically `skills/{skill-name}/`)
- `purpose_context`: e.g., `skill_extraction_from_methodology` (the standard case)

## Complexity levels

Match structure to content volume. Don't over-engineer; don't under-engineer.

| Level | Steps in workflow | Estimated lines total | Structure                              |
| ----- | ------------------ | --------------------- | -------------------------------------- |
| 1     | 3-5                | < 300                 | SKILL.md + rubric only                 |
| 2     | 5-8                | 300-800               | SKILL.md + 1-3 resource files + rubric |
| 3     | 8+                 | 800+                  | SKILL.md + 4-8 resource files + rubric |

Decide based on:
- Total workflow steps the methodology has
- Major decision points (each typically warrants a section)
- Number of distinct concepts that need explanation
- Examples needed (more examples → more lines → likely Level 2 or 3)

## SKILL.md structure (always required)

YAML frontmatter:
- `name`: lowercase letters, numbers, and hyphens only; ≤64 chars; no XML tags or reserved words ("anthropic", "claude")
- `description`: a nonempty YAML string, ≤1024 characters, with no XML tags. Write in third person and include both *what the skill does* AND *when to use it*, with specific trigger contexts or keywords. This is the discovery surface — Claude uses it to decide whether to invoke the skill. Put triggers inside this description, not in a separate `triggers` frontmatter field.

Use YAML quoting or a folded scalar (`>-`) when punctuation could be interpreted as YAML syntax. Parse the frontmatter and inspect the resulting string to catch unintended truncation or type conversion before delivery. See Anthropic's [description guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#writing-effective-descriptions).

Body sections (typical order):
- `# {Skill Name}` — title + one-paragraph framing
- `## Workflow` — checklist the calling agent can copy
- `## {Domain-specific sections}` — patterns, decision logic, key concepts
- `## Common patterns` — 2-4 named patterns with usage context
- `## Guardrails` — must-nots and anti-patterns
- `## Related` — pointers to adjacent skills (one level deep only)

## Resource file structure (Level 2 and 3)

Each resource file:
- Focused on one cohesive topic (don't sprawl)
- Add a table of contents to reference files longer than 100 lines; split when topics or navigation warrant it
- Cross-referenced from SKILL.md as a one-level-deep link
- Supplies the context and actionable detail needed by its reader. WHY/WHAT headings are one option, not a required format

Two grouping approaches:
- **By workflow step** (best for complex skills) — one resource file per major step, named for the step
- **By topic** (best for moderate skills) — `key-concepts.md`, `decision-framework.md`, `examples.md`

## Evaluation rubric

Include `resources/evaluators/rubric_{skill_name}.json` for this construction workflow. Choose distinct, observable criteria suited to the task (4-8 is a useful starting point, not a required count), each scored 1-5. Record the actual criteria and acceptance thresholds. Candidates include:

1. Description specificity (third person, what + when, triggers)
2. Workflow completeness (all major steps captured)
3. Pattern coverage (common cases addressed)
4. Guardrail clarity (must-nots are concrete)
5. Example quality (concrete situations that teach the decision)
6. Resource organization (files focused, one-level-deep links)
7. Token efficiency (no over-explanation; assumes Claude is smart)
8. Consistency (terminology stable; format matches across sections)
9. Triggers explicit (key phrases listed in description)
10. Verification evidence (actual checks and scenario results, with unrun cases marked unverified)

For this library, choose everyday situations for examples. Check the agent prompts, references, fixtures, sample data and evaluator text too. If a source uses a distressing incident, teach the same distinction with a low-stakes example. Label invented records and keep necessary safety guidance accurate.

Use the declared rubric threshold (3.5 by default) for self-assessment. A score does not prove runtime readiness. Report metadata checks and actual scenario results separately; planning a test does not mean it ran. Do not add unnecessary files or headings merely to improve a score.

## Output structure

```markdown
## Skill Construction Output

### Complexity assessment
Level: {1 | 2 | 3}
Rationale: {1-2 sentences}
Structure: {file list}

### Files created
- {target_dir}/SKILL.md ({line count} lines)
- {target_dir}/resources/{file}.md ({line count} lines) — {topic}
- ...
- {target_dir}/resources/evaluators/rubric_{name}.json ({criterion_count} criteria)

### Self-evaluation against the rubric
- Average score: {X / 5}
- Below-3 criteria: {list}
- Recommended next-pass focus: {1-2 specific improvements}

### Gaps from upstream synthesis-application
{For GO_WITH_GAPS or an explicitly overridden NO_GO, retain the original verdict, gap list, operator decision and permitted scope. State how each gap was addressed (filled with sourced evidence / deferred / surfaced as a TODO). An override permits construction; it does not establish completeness or a passing evaluation.}
```

## Anchoring against authoring best practices

Conform to Anthropic's [agent skills authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices):

- **Concise is key.** Only add context Claude doesn't already have. Challenge each piece: "does Claude need this explanation?"
- **Set appropriate degrees of freedom.** High freedom (text instructions) for judgment calls; low freedom (specific scripts) for fragile procedures.
- **Keep references one level deep.** SKILL.md links directly to resource files; essential instructions are reachable directly rather than hidden behind chains of references.
- **Workflow checklists for complex tasks.** Calling agent can copy and check off as it progresses.
- **Feedback loops.** Validator → fix errors → repeat.
- **Avoid Windows-style paths.** Forward slashes always.
- **Avoid offering too many options.** One default with an escape hatch beats five alternatives.
- **MCP tools use fully qualified names.** `ServerName:tool_name`.

## Common patterns

### Pattern A — From a methodology document (the standard skill-creation case)

The extracted components come from a methodology guide or framework doc. Workflow steps in SKILL.md mirror the methodology's steps. Resources cover decision logic, examples, and templates.

### Pattern B — From a research paper

Less common but valid. The extraction yields propositions and arguments more than steps. SKILL.md becomes a "how to apply this paper's framework to a downstream task" guide. Resources cover the paper's framework and worked examples.

### Pattern C — Refactoring an existing skill

The "extracted components" come from an existing skill that's grown too large or has overlap with another. The construction step writes a leaner version, deferring resources to focused files.

## Guardrails

1. **Respect the recorded synthesis gate.** GO proceeds. GO_WITH_GAPS requires the operator’s recorded decision to carry the gaps. NO_GO returns upstream unless an explicit operator override permits construction; remain within that scope and preserve the failed verdict and unresolved gaps. Construction must not manufacture missing source evidence.
2. **Keep the SKILL.md body under 500 lines.** Move detail into focused resources; this target is not a blanket limit on every supporting file.
3. **Keep the rubric task-specific.** This workflow produces a rubric, but its scores supplement actual validation and do not certify behavior.
4. **Don't over-engineer.** A 3-step methodology is Level 1 — don't build it as Level 3 because resources feel "more professional."
5. **Don't use Anthropic's reserved words in `name`.** "claude", "anthropic" — these violate the portable skill-authoring name restrictions.
6. **Don't claim test coverage you don't have.** Record whether a scenario was planned, executed, passed, failed, or blocked, and which model/runtime ran it. Leave unexecuted scenarios unverified.

## Related

- [`component-extraction`](../component-extraction/SKILL.md) — produces the input this skill consumes.
- [`synthesis-application`](../synthesis-application/SKILL.md) — runs immediately before this skill; its GO / GO_WITH_GAPS / NO_GO verdict gates this skill's invocation.
- [`evaluation-rubrics`](../evaluation-rubrics/SKILL.md) — the rubric construction in this skill's Step 6 mirrors the rubric design patterns there.
- The skill-creator skill at `skills/skill-creator/SKILL.md` invokes this skill as its Step 5.
