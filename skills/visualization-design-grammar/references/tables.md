# Derive a layout from a table

In a coaching session, ask the learner to finish “One mark represents …” and name the two things they want to compare. A key locates an observation. A measured value can determine a mark’s position on a scale. Sorting by that value changes which items sit next to each other.

## Work through one question

A library has one returns desk per branch and counts by branch, date and hour. Which desks need another cart at the same time?

- For one Saturday, give each branch a row and each hour a column. Read down a column for simultaneous peaks and across a row for duration. Distinguish a closed desk, an unreported hour and a measured zero.
- If capacity differs, compare returns per hour with each desk’s hourly capacity. Label units and the threshold. A peak in returns alone cannot establish a shortage.
- To compare Saturdays, use one grid per date. Keep branch order, hour boundaries and the color scale stable. For a typical Saturday, define how repeated observations combine and show how many dates contribute.
- Nest branch rows within districts if the reader compares branches within each district. Grouping can separate two branches that share carts.

Ask what would change if the reader only wanted the highest daily total. A sorted list with numbers can settle it. Use horizontal bars from zero to compare lengths or aligned dots with labeled ticks to inspect small gaps.

**Check the decision.** North and South both received 50 returns in an hour. North can handle 60 and South can handle 40. Counts alone produce a tie. Encoding returns minus capacity gives North −10 and South +10, making the overloaded desk visible.

## Choose the comparison

| Reader’s task | Candidate | What to check |
|---|---|---|
| Compare two measures per branch | Scatterplot of opening hours versus returns | Overlap can hide branches. Inspect whether larger branches explain the association. |
| Track a sequence | Line through hourly values | Leave gaps for missing readings. Use separate dots if adjacency has no meaning. |
| Compare totals and parts | Stacked bars for mutually exclusive return types | Interior segments lack a common baseline. Align the type of interest separately. |
| See a changing mix | Streamgraph with a moving baseline | Isolate one series on a fixed axis for precise comparisons. |
| Look for similar profiles | Heatmap with rows clustered by similarity | Explain the similarity measure. Keep hours chronological for staffing. |
| Scan many variable pairs | Scatterplot matrix | Enlarge promising pairs and check individual observations. |
| Follow a record across attributes | Parallel coordinates | Highlight a record, check axis direction and reorder axes to test a different pair. |

## Challenge the geometry

### Cycles and layers

- A circle keeps midnight beside the previous hour. Test a straight time axis cut at a quiet hour too. Radial bars change wedge area as well as length. Compare near-equal values on aligned axes. Pie slices require a meaningful whole.
- A stack of 3D curves can hide the back rows. Try a flat grid. For many dates, group similar daily curves and mark each date’s group on a calendar. Inspect individual days within a group for exceptions.
- To see an unusual trace among overlapping cycles, temporarily pull individual layers apart. Realign the traces before judging differences in timing.

### Density and legibility

For a dense overview of code changes, draw a strip per file with one tick per changed line and let the reader open that line. In a space-filling layout, state what determines area and provide access to items too small to label.

Test the hardest comparison at the final size. If the reader must remember a previous screen, place the relevant values side by side.

## Sources

[Munzner on tables](https://www.cs.ubc.ca/~tmm/courses/547-17/slides/tables-d3-4x4.pdf) · [Van Wijk and van Selow on recurring daily patterns](https://vanwijk.win.tue.nl/clv.pdf) · [Separating superimposed signal traces](https://pure.etsmtl.ca/en/publications/a-layer-oriented-interface-for-visualizing-time-series-data-from-/)
