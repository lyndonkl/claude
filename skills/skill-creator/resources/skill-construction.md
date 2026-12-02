# Skill Construction

This resource supports **Step 5** of the Skill Creator workflow.

**Input files:** `$SESSION_DIR/global-context.md`, `$SESSION_DIR/step-4-output.md`
**Output files:** `$SESSION_DIR/step-5-output.md`, actual skill files created in target directory, updates `global-context.md`

**Stage goal:** Build the actual skill files following standard structure.

---

## Why Complexity Level

### WHY Complexity Assessment Matters

Complexity determines skill structure:
- **Simple skills:** SKILL.md only (no resources needed)
- **Moderate skills:** SKILL.md + 1-3 focused resource files
- **Complex skills:** SKILL.md + 4-8 resource files

**Mental model:** Don't build a mansion when a cottage will do. Match structure to content needs.

Over-engineering (too many files for simple content): maintenance burden, navigation difficulty
Under-engineering (too little structure for complex content): bloated files, poor organization

### WHAT Complexity Levels Exist

**Levels:**

**Level 1 - Simple:** 3-5 steps, < 300 lines total → SKILL.md + rubric only

**Level 2 - Moderate:** 5-8 steps, 300-800 lines → SKILL.md + 1-3 resource files + rubric

**Level 3 - Complex:** 8+ steps, 800+ lines → SKILL.md + 4-8 resource files + rubric

---

### WHAT to Decide

**Assess your extracted content:**

**Count:**
- Total workflow steps: [X]
- Major decision points: [X]
- Key concepts to explain: [X]
- Examples needed: [X]
- Total estimated lines: [X]

**Complexity level:** [1 / 2 / 3]

**Rationale:** [Why this level fits]

**Proposed structure:** [List of files]

**Present to user:** "Based on content volume, I recommend [LEVEL] complexity. Structure: [FILES]. Does this make sense?"

---

## Why Plan Resources

### WHY Resource Planning Matters

Resource files should be:
- **Focused:** Each file covers one cohesive topic
- **Referenced:** Linked from SKILL.md workflow steps
- **Sized appropriately:** Split by cohesive topic and add a table of contents to references over 100 lines
- **Useful structure:** Context and actions are clear; WHY/WHAT headings are optional

**Mental model:** Resource files are like appendices - referenced when needed, not read linearly.

Poor planning: overlapping content, unclear purpose, navigation difficulty, files too large or too granular.

### WHAT to Plan

#### Grouping Principles

**Group related content into resource files based on:**

**By workflow step** (for complex skills):
- One resource per major step
- Contains WHY/WHAT for all sub-steps
- Example: `inspectional-reading.md` for Step 1

**By topic** (for moderate skills):
- Group related concepts
- Example: `key-concepts.md`, `decision-framework.md`, `examples.md`

**By type** (alternative):
- All principles in one file
- All examples in another
- All templates in another

---

#### Resource File Template

**Optional template when rationale and action need separate explanation:**

```markdown
# [Resource Name]

This resource supports **Step X** of the [Skill Name] workflow.

---

## Why [First Topic]

### WHY This Matters

[Brief explanation activating context, not over-explaining]

### WHAT to Do

[Specific instructions, options with tradeoffs, user choice points]

---

## Why [Second Topic]

### WHY This Matters

...

### WHAT to Do

...
```

---

#### File Naming

**Use descriptive, kebab-case names:**
- ✅ `inspectional-reading.md`
- ✅ `component-extraction.md`
- ✅ `evaluation-rubric.json`
- ❌ `resource1.md`
- ❌ `temp_file.md`

---

### WHAT to Document

```markdown
## Resource Plan

**Complexity level:** [Level 1/2/3]

**Resource files:**

1. **[filename.md]**
   - Purpose: [What this covers]
   - Linked from: [Which SKILL.md steps]
   - Estimated lines: [X]

2. **[filename.md]**
   - Purpose: [What this covers]
   - Linked from: [Which SKILL.md steps]
   - Estimated lines: [X]

3. **evaluation-rubric.json**
   - Purpose: Quality scoring
   - Linked from: Final validation step

**Total files:** [X]
```

**Present to user:** "Here's the resource structure plan. Any changes needed?"

---

## Why SKILL.md Structure

### WHY Standard Structure Matters

Use structure that fits the task:
- **YAML frontmatter:** For skill identification and discovery
- **Purpose and context:** Explain what the task needs without a mandatory heading
- **Workflow:** Clear actions in the order needed; a checklist helps complex tasks
- **Navigation and resources:** Add links and a table of contents when they help readers find detail

**Mental model:** SKILL.md is the "main" file - everything starts here.

Discovery depends on metadata; the body should make execution clear. No universal set of body headings is required for invocation.

### WHAT to Include

#### 1. YAML Frontmatter

```yaml
---
name: skill-name
description: >-
  Converts [SOURCE MATERIAL] into [OUTPUT]. Use when [SPECIFIC TASK,
  INPUT CONTEXT, OR USER REQUEST].
---
```

**Critical:** The description explains both what the skill does and when to use it, in third person. Include specific trigger contexts or keywords inside `description`; do not add a separate `triggers` frontmatter field. Keep workflow details in the body.

Follow Anthropic's [skill structure and description guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#writing-effective-descriptions):
- `name`: lowercase letters, numbers, and hyphens only; at most 64 characters; no XML tags or reserved words (`anthropic`, `claude`).
- `description`: a nonempty YAML string of at most 1024 characters, with no XML tags.
- Use YAML quoting or a folded scalar (`>-`) when punctuation could be interpreted as YAML syntax. Parse the frontmatter and inspect the resulting string to catch unintended truncation or type conversion.

**Incomplete (missing when):** `description: Extracts reusable skills from methodology documents.`
**Incomplete (missing what):** `description: Use when the user supplies a methodology document.`
**Good:** `description: Converts methodology documents into reusable Claude Code skills with workflow instructions and resources. Use when the user asks to turn a document or framework into a skill.`

---

#### 2. Title and Table of Contents

Use a clear title. Add a table of contents when it improves navigation; reference files over 100 lines should have one. Short, simple skills do not need a redundant contents section.

#### 3. Read This First

Supply necessary purpose, inputs and context, either in an opening paragraph or a section. A literal "Read This First" heading and a collaborative interaction pattern are not required for every skill.

#### 4. Workflow Section

Use ordered steps when sequence matters. For complex workflows, a copyable checklist can help; the literal phrase "COPY THIS CHECKLIST" is not required.

#### 5. Step Details

Format: Step heading, Goal statement, Sub-tasks with resource links or inline instructions.

---

### WHAT to Validate

**Check:**
- ✅ YAML frontmatter parses; name and description satisfy the limits above
- ✅ Description states what the skill does and when to use it, in third person
- ✅ Navigation is sufficient for the file length and task
- ✅ Necessary inputs and context are available
- ✅ Workflow actions and ordering are clear
- ✅ All steps have goals and sub-tasks
- ✅ Required resources have correct links and clear read/run guidance
- ✅ SKILL.md body is under 500 lines

---

## Why Resource Structure

### WHY WHY/WHAT Format Matters

One useful resource pattern is:
- **WHY sections:** Activate relevant context, explain importance
- **WHAT sections:** Provide specific instructions, present options

**Mental model:** WHY primes the LLM's activation space; WHAT provides execution guidance.

Include rationale when it resolves ambiguity; omit explanations the model already knows. Include concrete execution guidance wherever the task needs it. Templates, schemas and code may use their native structure.

### WHAT to Include in Resources

#### WHY Section Format

Explains what this accomplishes, why it's important, how it fits in the process. Optional mental model. Keep focused - don't over-explain.

#### WHAT Section Format

Specific instructions in clear steps. If options exist, present each with: when to use, pros, cons, how. Mark user choice points.

---

### WHAT to Validate

**For each resource file, check:**
- ✅ Each section provides the context or actionable detail needed for its purpose
- ✅ WHY explains importance without over-explaining
- ✅ WHAT provides concrete, actionable guidance
- ✅ Options presented with trade-offs when applicable
- ✅ User choice points clearly marked
- ✅ Longer references have useful navigation and focused topics

---

## Why Evaluation Rubric

### WHY Rubric Matters

The rubric enables:
- **Self-assessment:** The author can compare work against stated criteria
- **Quality standards:** Clear criteria for success
- **Improvement identification:** Know what needs fixing
- **User transparency:** User sees quality assessment

**Mental model:** Rubric is like a grading rubric for an assignment - objective criteria for evaluation.

This construction workflow includes a rubric for review. Its scores are self-assessment, not proof of runtime behavior; actual validation and scenario results remain separate evidence.

### WHAT to Include

#### JSON Structure

```json
{
  "criteria": [
    {
      "name": "[Criterion Name]",
      "description": "[What this measures]",
      "scores": {
        "1": "[Description of score 1 performance]",
        "2": "[Description of score 2 performance]",
        "3": "[Description of score 3 performance]",
        "4": "[Description of score 4 performance]",
        "5": "[Description of score 5 performance]"
      }
    }
  ],
  "threshold": 3.5,
  "passing_note": "Average score must be ≥ 3.5 for this rubric review to pass. Scores below 3 require revision. Report executed checks and unrun scenarios separately; the score alone does not establish runtime readiness."
}
```

---

#### Standard Criteria

**Recommended criteria for skills:**

1. **Completeness:** Are all required components present?
2. **Clarity:** Are instructions clear and unambiguous?
3. **Actionability:** Can this be followed step-by-step?
4. **Structure:** Is organization logical and navigable?
5. **Examples:** Are sufficient examples provided?
6. **Description & triggers:** Does the description state what the skill does and when to use it, in third person, with specific trigger contexts?

**Customize based on skill type** - add domain-specific criteria as needed.

---

#### Scoring Guidelines

**Score scale:**
- **5:** Excellent - exceeds expectations
- **4:** Good - meets all requirements well
- **3:** Adequate - meets minimum requirements
- **2:** Needs improvement - significant gaps
- **1:** Poor - major issues

**Threshold:** Average ≥ 3.5 recommended

---

### WHAT to Validate

**Check rubric:**
- ✅ Criteria are distinct and appropriate to the task; report their actual count
- ✅ Each criterion has clear descriptions for scores 1-5
- ✅ Criteria are measurable (not subjective)
- ✅ Threshold is specified
- ✅ JSON is valid

---

## Write Step 5 Output

After completing skill construction and verifying files, write to output file:

```bash
cat > "$SESSION_DIR/step-5-output.md" << 'EOF'
# Step 5: Skill Construction Output

## Complexity Level

**Level:** [1/2/3] - [Simple/Moderate/Complex]
**Rationale:** [Why this level]

## Resource Plan

**Files created:**
1. SKILL.md ([X] lines) - Main skill file
2. resources/[filename1].md ([X] lines) - [Purpose]
3. resources/[filename2].md ([X] lines) - [Purpose]
...
N. resources/evaluation-rubric.json - Quality scoring

**Total files:** [X]

## Skill Location

**Path:** [Full path to created skill directory]

## File Verification

**Line counts:**
- ✅ SKILL.md: [X]/500 lines
- [file1].md: [X] lines; [navigation/topic-splitting assessment]
- [file2].md: [X] lines; [navigation/topic-splitting assessment]
...

**Structure checks:**
- ✅ YAML frontmatter parses; name and description satisfy the documented limits
- ✅ Description states what the skill does and when to use it, in third person
- ✅ Navigation is sufficient for the file length and task
- ✅ Workflow steps and necessary decision points are clear
- ✅ All resource links valid
- ✅ Resource structure fits the content and supports selective reading
- ✅ Rubric JSON valid

## User Validation

**Status:** [Approved / Needs revision]
**User notes:** [Feedback]

EOF
```

**Update global context:**

```bash
cat >> "$SESSION_DIR/global-context.md" << 'EOF'

## Step 5 Complete

**Skill created at:** [path]
**Files:** [count]
**SKILL.md body under 500 lines:** [Yes/No]
**Reference navigation reviewed:** [Result]
**Ready for validation:** Yes

EOF
```

**Next step:** Step 6 (Validation) will read `global-context.md` + `step-5-output.md` + actual skill files.
