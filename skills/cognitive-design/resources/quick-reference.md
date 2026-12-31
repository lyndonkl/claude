# Quick Reference

This resource provides rapid access to core cognitive design principles and quick validation checks.

---

## Why Quick Reference

### WHY This Matters

Quick references enable:
- **Fast decision-making** during active design work
- **Rapid validation** without deep dive into theory
- **Team alignment** through shared heuristics
- **Design advocacy** with memorable, citable principles

**Mental model:** Like a cheat sheet or checklist for design decisions - quick lookups when you need them.

Without quick reference: slowed workflow, inconsistent application, forgetting key principles under time pressure.

---

## What to Use

### 20 Core Actionable Principles

#### Attention & Perception

1. **Selective Salience:** Use preattentive features (color, contrast, motion, size) sparingly for critical elements only; overuse overwhelms
2. **Visual Hierarchy:** Organize by importance using size, contrast, position, spacing; guide attention along F-pattern or Z-pattern
3. **Perceptual Grouping:** Use proximity (close = related), similarity (alike = grouped), continuity (aligned = connected), closure (mind fills gaps)
4. **Figure-Ground Distinction:** Ensure clear separation between foreground content and background

#### Memory & Cognition

5. **Working memory.** Group related items and keep context visible so readers can compare without recalling earlier states.
6. **Recognition Over Recall:** Make options visible rather than requiring memory; show current state, breadcrumbs, available actions
7. **Chunking Strategy:** Group related information into meaningful units (phone: 555-123-4567; navigation: categories not flat list)
8. **Progressive Disclosure:** Reveal complexity gradually; show only what's immediately needed, provide details on demand

#### Encoding & Communication

9. **Visual encoding.** Use labels, regions or hue for identity, sorted positions for rank and a shared quantitative scale for comparing amounts.
10. **Data-Ink Maximization:** Remove decorative elements that don't convey information; maximize proportion showing actual data
11. **Dual Coding:** Combine relevant visuals with text (two memory traces); use audio narration with complex visuals
12. **Spatial Contiguity:** Place labels/annotations adjacent to content they describe; prevent split-attention

#### Consistency & Standards

13. **Pattern Consistency:** Use predictable, familiar patterns (standard icons, conventional layouts, platform norms)
14. **Terminology Consistency:** Use same words for same concepts throughout
15. **Natural Mapping:** Align controls with effects intuitively (increase volume = move up; zoom in = pinch outward)

#### Feedback & Interaction

16. **Immediate Feedback:** Provide visible response to every action within milliseconds (loading states, confirmations, validation)
17. **Visible State:** Externalize system state to interface (show active filters, current page, progress); don't rely on user memory
18. **Error Prevention First:** Constrain inputs, disable invalid actions, provide guidance before errors; when errors occur, provide contextual recovery

#### Emotional & Behavioral

19. **Emotional Calibration:** Pleasant aesthetics improve problem-solving; frustration narrows attention and reduces working memory
20. **Behavioral Guidance:** Use visual emphasis, clear calls-to-action, ethical nudges to guide toward desired outcomes

---

### 3-Question Quick Check

**Use this for rapid validation:**

#### Question 1: Attention
**"Is it obvious what to look at first?"**
- [ ] Visual hierarchy is clear (primary vs secondary vs tertiary)
- [ ] Most important element is preattentively salient (but not overwhelming)
- [ ] Layout follows predictable scanning pattern (F or Z)

**If NO:** Increase size/contrast of primary elements, reduce visual weight of secondary items, establish clear entry point

---

#### Question 2: Memory
**"Are the state and options needed for the task shown, rather than requiring recall?"**
- [ ] Current state is visible (filters, progress, location)
- [ ] Options are presented, not requiring recall
- [ ] Values needed for the comparison remain visible together

**If NO:** Externalize state to interface, show don't tell, chunk information into groups

---

#### Question 3: Clarity
**"Can someone unfamiliar understand this in 5 seconds?"**
- [ ] Purpose/main message is immediately graspable
- [ ] No unnecessary decorative elements competing for attention
- [ ] Terminology is familiar or explained

**If NO:** Simplify, add labels/titles, remove extraneous elements, use annotations to guide interpretation

**If all three are YES → design is likely cognitively sound**

---

### Common Decision Rules

#### Chart Selection

| Reader’s question | Try | Check |
|---|---|---|
| Which branch is first? | Sort labeled rows by rank. | Rank alone leaves the size of the lead unknown. |
| By how much? | Use dots on a common scale or bars from zero. | Label close values. For exact lookup, consider a table. |
| How did it change? | Trace a line over time or show discrete totals with bars. | Identify missing observations. |
| How are values distributed? | Show points, a histogram or a box plot. | Check whether grouping hides a peak. |
| How much of the whole? | Use a labeled pie for a clear share or a stack to show a total. | For close shares, align the parts on a common scale. |
| Which observations stand out? | Inspect a scatterplot for two measured variables. | Check overlap and outliers against the source records. |

#### Color Usage

- **Identity.** Use distinguishable hues with direct labels or shapes.
- **Order.** For ordered levels, try a lightness progression with labeled steps.
- **Amount.** For a broad gradient, use a sequential scale. Use aligned position for fine differences.
- **Deviation.** Center a diverging scale on a meaningful reference. Distinguish missing values from that reference.
- **Alerts.** Reserve emphasis for actionable changes. Include text or a symbol so color can be omitted.

---

#### Chunking Information

**Long lists (>7 items)**
→ **Action:** Group into 3-7 categories with visual separation
→ **Why:** Working memory limit; chunking fits capacity

**Multi-step processes**
→ **Action:** Break into 3-5 steps, show progress indicator
→ **Why:** Progressive disclosure reduces overwhelm, visible state reduces anxiety

**Form fields**
→ **Action:** 4-6 fields per screen; group related fields with proximity/backgrounds
→ **Why:** Fits working memory; Gestalt proximity shows relationships

**Navigation menus**
→ **Action:** 5-7 top-level categories max
→ **Why:** Decision time increases with choices (Hick's Law)

---

#### Error Handling

**Error message location**
→ **Action:** Next to problematic field, not top of page
→ **Why:** Gestalt proximity; spatial contiguity reduces cognitive load

**Error message language**
→ **Action:** Plain language ("Password must be 8+ characters") not error codes
→ **Why:** Reduces interpretation load, especially under stress

**Error prevention**
→ **Action:** Disable invalid actions, constrain inputs, validate inline
→ **Why:** Prevention > correction; immediate feedback enables learning

**Error recovery**
→ **Action:** Show what to fix, auto-focus to field, keep prior input visible
→ **Why:** Recognition over recall; reduce motor effort

---

#### Typography & Layout

**Heading hierarchy**
→ **Action:** Use size + weight to distinguish levels (H1 > H2 > H3 > body)
→ **Why:** Visual hierarchy guides scanning, shows structure

**Line length**
→ **Action:** 50-75 characters per line for body text
→ **Why:** Longer lines cause eye strain; shorter disrupt reading rhythm

**Whitespace**
→ **Action:** Use to separate unrelated groups, create breathing room
→ **Why:** Gestalt principle - separated = unrelated; crowding increases cognitive load

**Alignment**
→ **Action:** Left-align text in Western contexts; align related elements
→ **Why:** Gestalt continuity; consistent starting point aids scanning

---

### Design Heuristics at a Glance

#### Tufte's Principles
- **Maximize data-ink ratio:** Remove chart junk, keep only ink showing data
- **Graphical integrity:** Visual representation matches data proportionally
- **Small multiples:** Repeated structure enables comparison across conditions

#### Norman's Principles
- **Visibility:** State and options should be visible
- **Affordances:** Controls suggest their use (buttons look pressable)
- **Feedback:** Every action gets immediate, visible response
- **Mapping:** Controls arranged to match effects spatially
- **Constraints:** Prevent errors by limiting invalid actions

#### Gestalt Principles (Quick)
- **Proximity:** Close = related
- **Similarity:** Alike = grouped
- **Continuity:** Aligned = connected
- **Closure:** Mind completes incomplete figures
- **Figure-Ground:** Foreground vs background separation

#### Cognitive Load Principles
- **Intrinsic load:** Task complexity (can't change)
- **Extraneous load:** Bad design (MINIMIZE THIS)
- **Germane load:** Meaningful learning effort (support this)

#### Mayer's Multimedia Principles (Quick)
- **Multimedia:** Words + pictures > words alone
- **Modality:** Audio + visual > text + visual (splits load)
- **Contiguity:** Place text near corresponding graphic
- **Coherence:** Exclude extraneous content
- **Segmenting:** Break into user-paced chunks

---

### When to Use Which Framework

**Cognitive Design Pyramid**
→ **Use when:** Comprehensive quality check needed, evaluating all dimensions of design
→ **Tiers:** Perception → Coherence → Emotion → Behavior

**Design Feedback Loop**
→ **Use when:** Designing interactive interfaces, ensuring each screen answers user questions
→ **Stages:** Perceive → Interpret → Decide → Act → Learn

**Three-Layer Visualization Model**
→ **Use when:** Creating data visualizations, checking data quality through to interpretation
→ **Layers:** Data → Encoding → Interpretation

---

### 5-Second Tests

**Dashboard:** Can user identify current status within 5 seconds?

**Form:** Can user determine what information is needed within 5 seconds?

**Visualization:** Can user grasp main insight within 5 seconds?

**Infographic:** Can user recall key message after 5 seconds viewing?

**Interface:** Can user identify primary action within 5 seconds?

**If NO to any → simplify, strengthen hierarchy, add annotations**

---

### Common Rationales for Advocacy

**“Why use bars for these shares?”**

The reader needs to compare 26% with 24%. With zero-based bars on the same scale, the endpoints line up for comparison. Label the two-percentage-point gap if the exact lead matters.

**"Why simplify the interface?"**
→ "Working memory holds only 4±1 chunks. Current design exceeds this, causing cognitive overload. Chunking into groups fits human capacity and improves task completion."

**"Why inline validation?"**
→ "Immediate feedback enables learning through the perception-action loop. Delayed feedback breaks the cognitive connection between action and outcome."

**"Why not use red for all negative values?"**
→ "Preattentive salience depends on contrast. If everything is red, nothing stands out (alert fatigue). Reserve red for true threshold violations requiring immediate action."

**"Why accessible color schemes?"**
A direct label or distinct shape keeps each series identifiable when the colors look similar. Test the task without color.
