# Data Visualization

This resource provides cognitive design principles specifically for charts, dashboards, and data-driven presentations.

**Covered topics:**
1. [Choosing a chart for the task](#why-chart-selection-matters)
2. Dashboard hierarchy and grouping
3. Progressive disclosure for interactive exploration
4. Narrative data visualization

---

## Why Data Visualization Needs Cognitive Design

### WHY This Matters

**Core insight:** Data visualization is cognitive communication - the goal is insight transfer from data to human understanding. Success requires matching visual encodings to human perceptual strengths.

**Common problems:**
- Wrong chart type chosen (pie when bar would be clearer)
- Dashboards overwhelming users with too many metrics
- Interactive tools causing anxiety (users fear getting lost)
- Data stories lacking clear narrative guidance

**How cognitive principles help:**
- Match each visual cue to the relationship readers need to see
- Design dashboards within working memory limits (chunking, hierarchy)
- Structure exploration to reduce cognitive load (progressive disclosure, visible state)
- Guide interpretation through annotations and narrative flow

**Mental model:** Data visualization is a translation problem - translating abstract data into visual form that human perception can process efficiently.

---

## What You'll Learn

**Four key areas:**

1. **Chart Selection:** Match visualization type to user task and perceptual capabilities
2. **Dashboard Design:** Organize multiple visualizations for at-a-glance comprehension
3. **Interactive Exploration:** Enable data investigation without overwhelming or losing users
4. **Narrative Visualization:** Tell data stories with clear flow and guided interpretation

---

## Why Chart Selection Matters

Decide what the reader should be able to conclude. A familiar chart may let someone identify the largest group but make the difference between two groups difficult to recover. Compare alternatives using the same data, reading task and display size.

### Compare amounts or ranks

Use labeled rows for identity. Order them by a value when rank matters, retaining a meaningful sequence such as weekday order when that matters more. Use a shared quantitative axis for amount. Bars measured by length require a zero baseline. A labeled dot plot can use an explicit narrower range for small differences. For exact lookup, a table may be enough.

**Example.** Three returns desks handled 98, 100 and 102 books in an hour. Bars starting at 96 would give them visible lengths of 2, 4 and 6 units and greatly overstate the relative difference. Use zero-based bars for the totals or a dot plot labeled in books per hour for the small gaps.

### Show change

Join observations only when their order and the connection between them make sense. For monthly sales, use lines to trace a trend or bars to emphasize discrete totals. Preserve missing intervals. When readers lose a particular line at crossings, try direct labels, selective emphasis or aligned panels.

### Understand a distribution

Compare a histogram under different bin widths and offsets before interpreting peaks. A box plot makes medians and spread easy to compare but can hide multiple peaks. With few observations, show individual points. Include sample size and explain any whisker rule.

### Compare shares of a whole

Check that the parts form a meaningful whole. A labeled pie can convey a dominant share. For close values, compare aligned dots or bars. A stack makes the total visible, but interior segments move with the segments below them. A treemap adds containment when nested membership matters.

**Example.** Three book formats account for 50%, 26% and 24% of returns. A pie can show that one format accounts for half. To see which of the other two leads by two percentage points, line up their endpoints and label the shares. [Research on pie reading](https://www.tableau.com/research/publications/evidence-area-primary-visual-cue-pie-charts) cautions against attributing every judgment to angle alone.

### Inspect associations and exceptions

Plot two measured variables by position. Check whether observations overlap before interpreting an empty or crowded area. Use shape or hue for a third, categorical field only if readers can tell groups apart at actual size. Explain transformations such as a log scale and check how they affect the apparent relationship.

### Compare across groups

Repeat the same chart by group. Keep scales aligned for absolute comparisons. If individual trends need separate ranges, mark those ranges clearly and explain that equal heights across panels may mean different values. Put the panels people compare most often next to each other.

### Decide whether depth helps

A stack of 3D daily profiles can hide a peak behind another day. Perspective can also change apparent length and tilt labels. Try a day-by-hour grid and aligned profiles for selected days. If the task concerns the actual shape of a three-dimensional object, rotation can reveal its structure. Provide a stable slice or scale for measurement.

---

## Why Dashboard Design Matters

### WHY This Matters

**Core insight:** Dashboards combine many visualizations competing for limited attention - without clear hierarchy and grouping, users experience cognitive overload.

**Problems dashboards solve:**
- At-a-glance status monitoring
- Quick decision-making
- Pattern detection across metrics

**Cognitive challenges:**
- Information density overwhelming working memory
- No clear entry point (where to look first?)
- Related metrics not visually grouped
- Excessive scrolling breaks mental model

**Mental model:** Dashboard is like airplane cockpit - instruments grouped by system, critical alerts preattentively salient, most important gauges in pilot's direct view.

---

### WHAT to Apply

#### Visual Hierarchy for Dashboards

**Principle:** Establish clear focal point with size, position, and contrast

Choose the organization around a decision. Put the current status and its reference in the reader’s line of sight. Group supporting measures by the questions they answer and let readers inspect details where needed.

**Example.** A store dashboard can show revenue, conversion and visits together, with traffic sources alongside the trend and individual orders available on demand. For a support team investigating failed orders, put those exceptions first.

---

#### Gestalt Grouping for Clarity

**Principle:** Use proximity, similarity, and whitespace to show relationships

**Proximity:** Related metrics close, unrelated separated by whitespace
**Similarity:** Consistent styling (same charts styled same way, color encoding consistent)
**Example:** Traffic panel (sessions, pageviews, bounce), Conversion panel (rate, revenue, AOV) separated by whitespace, red for errors throughout

---

#### Chunking for Working Memory

Group related measures by task. Keep the reference values visible so a comparison does not require remembering a previous screen. Test the grouping by asking which figures belong together and why.

---

#### Preattentive Salience for Alerts

Reserve strong emphasis for the change that needs attention. A small decline may be routine. If a decline crosses a stated threshold, mark it with a label or symbol as well as color.

---

#### Data-Ink Ratio Maximization

Remove decoration that interferes with reading. Retain useful gridlines, labels, references and annotations. Check whether readers can still locate a value after simplifying the display.

---

## Why Progressive Disclosure Matters

### WHY This Matters

Start with an overview when readers need to find patterns. Provide a direct route to a known item when lookup is the goal. Preserve enough context for readers to return to the comparison.

**Shneiderman's Mantra:** "Overview first, zoom and filter, then details on demand"

**Benefits:**
- Reduces initial cognitive load (don't show everything at once)
- Provides context before detail (prevents disorientation)
- Enables personalized investigation (users drill into what they care about)
- Lowers anxiety (visible state shows "where am I", undo provides safety)

**Mental model:** Like Google Maps - start with full map view (overview), zoom to neighborhood (filter), click building for details (details on demand).

---

### WHAT to Apply

#### Overview Level

**Purpose:** Provide context and entry point

**Design principles:**
```
Show the overall pattern, main trends and any exceptions that need attention.
Make individual records available for inspection.
```

**Example:**
```
Sales Dashboard Overview:
- Total sales number (aggregated)
- Trend line (last 90 days)
- Top 3 performing regions (summary)
User understands: "Sales are up 12% this quarter, West region leading"
```

---

#### Filter/Zoom Level

**Purpose:** Focus on subset of interest

**Design principles:**
```
Show: Filtered results clearly
Externalize: Active filters as visible chips/tags (recognition, not recall)
Enable: Easy modification (click chip to remove filter)
Provide: Clear "Reset all filters" option
```

**Example:**
```
User clicks "West region" from overview:
- Dashboard updates to show only West region data
- Visible chip at top: "Region: West" with X to remove
- Breadcrumb: "All Regions > West"
- "Reset" button returns to overview
User sees: "I'm viewing West region data, can easily get back"
```

---

#### Details on Demand Level

**Purpose:** Reveal specifics only when needed

**Design principles:**
```
Trigger: Hover, click, or expand action (not visible by default)
Show: Granular data, additional metrics, raw numbers
Position: Tooltip, modal, or expandable section (doesn't disrupt main view)
```

**Example:**
```
User hovers over data point on trend line:
- Tooltip appears: "June 15, 2024: $45,234 sales, 234 orders, $193 AOV"
- User moves mouse away: Tooltip disappears
- Main chart unchanged (not cluttered with all this detail by default)
```

---

#### State Visibility

**Principle:** Always show current navigation state - don't make users remember

**Critical state to externalize:**
```
✓ Active filters (as removable chips)
✓ Current zoom level or time range
✓ Drilled-down path (breadcrumbs)
✓ Sorting/grouping applied
✓ Comparison baseline (if comparing to previous period)
```

**Example implementation:**
```
Dashboard header always shows:
- Time range: "Last 30 days" (clickable to change)
- Filters: [Region: West] [Product: Widget] (each with X to remove)
- Comparison: "vs. previous 30 days" (toggle on/off)
- Breadcrumb: "Overview > West > Widget Sales"

User never wonders: "What am I looking at? How did I get here?"
```

---

## Why Narrative Visualization Matters

### WHY This Matters

**Core insight:** People naturally seek stories with cause-effect and chronology - structuring data as narrative chunks information meaningfully and aids retention.

**Benefits of narrative structure:**
- Easier to process (story arc vs heap of facts)
- Better retention (narrative = memorable)
- Guided interpretation (annotations prevent misunderstanding)
- Emotional engagement (storytelling activates empathy)

**Mental model:** Data journalism isn't a data dump - it's a guided tour where the designer leads readers to insights.

---

### WHAT to Apply

#### Narrative Structure

**Classic arc:** Context → Problem/Question → Data/Evidence → Resolution/Insight

**Application to visualization:**

**Context (What's the situation?):**
```
- Title that sets stage: "U.S. Solar Energy Adoption 2010-2024"
- Subtitle: "How policy changes drove growth"
- Brief intro text or annotation providing background
```

**Problem/Question (What are we investigating?):**
```
- Visual question posed: "Did tax incentives accelerate adoption?"
- Annotation highlighting the question point on chart
```

**Data/Evidence (What does data show?):**
```
- Chart showing trend with clear inflection point
- Annotation: "Tax credit introduced 2015" with arrow to spike
- Supporting data: % increase after policy vs before
```

**Resolution/Insight (What did we learn?):**
```
- Conclusion annotation: "Adoption rate tripled post-incentive"
- Implications: "States with stronger incentives saw faster growth"
- Call-to-action or next question (optional)
```

---

#### Annotation Strategy

**Principle:** Guide attention to key insights; prevent misinterpretation

**Types of annotations:**

**Callout boxes:**
```
Purpose: Highlight main insight
Position: Near relevant data point
Style: Contrasting color or background
Content: 1-2 sentences max ("Sales spiked 45% after campaign launch")
```

**Arrows/Lines:**
```
Purpose: Connect explanation to data
Use: Point from text to specific data element
Example: Arrow from "Product launch" text to spike in line chart
```

**Shaded regions:**
```
Purpose: Mark time periods or ranges
Use: Highlight recession periods, policy changes, events
Example: Gray shaded region "COVID-19 lockdown Mar-May 2020"
```

**Direct labels:**
```
Purpose: Replace legend lookups
Use: Label lines/bars directly instead of requiring legend
Example: Line chart with "North region" text next to the line (not legend box)
```

**Application rule:**
```
Annotate: Main insight (what users should notice)
Annotate: Unusual events (explain outliers/anomalies)
Don't annotate: Obvious patterns (if trend is clear, don't state "going up")
Test: Can user grasp message without annotations? If not, add guidance
```

---

#### Scrollytelling

**Definition:** Visualization that updates or highlights aspects as user scrolls

**Benefits:**
- Maintains context (chart stays visible while story progresses)
- Reveals complexity gradually (progressive disclosure in narrative form)
- Engaging (interactive storytelling)

**Application pattern:**

**Example progression:** Start with full context (0%) → Highlight specific periods as user scrolls (33%, 66%) → End with full picture + projection (100%). Chart stays visible, smooth transitions, user can scroll back, provide skip option.
