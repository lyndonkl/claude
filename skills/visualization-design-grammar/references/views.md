# Decide which views belong together

Name the comparison that earns a second panel. An overview locates an item. A detail panel explains it. Two aligned charts can reveal a difference.

## Worked example · Link a branch map to an hourly grid

A coordinator wants to compare peak times at nearby branches. Show a map symbol per branch and a grid of branches by hour for the same Saturday.

| Decision | Proposed behavior | Why it matters |
|---|---|---|
| Identity | Match a map symbol to every cell with the same branch ID. | Sorting rows or renaming a branch preserves the link. |
| Map → grid | Outline the branch row while retaining the other rows. | A filter would remove the very comparison the reader needs. |
| Grid → map | Mark the corresponding branch and label the selected hour in the grid. | A branch symbol alone cannot identify an hour. |
| Scales | Use a shared count scale across cells. | Equal counts stay comparable across branches. |
| Navigation | Keep map pan local. Show whether a chosen branch lies outside the viewport. | The map extent need not define the population in the grid. |
| Missing data | Distinguish closed, observed zero and unknown. Retain branches without hourly data. | A blank row could otherwise imply an idle branch. |

If a reader instead wants totals **within the map bounds**, let them opt into that filter. Label the new denominator and provide a way back. Test that clearing an hour selection preserves an intentional geographic filter.

## Choose a relationship between views

- **Same records, different encodings.** Brush a range in a scatterplot to highlight those records in a linked histogram. Compare the selected count with the whole bin.
- **Subset and whole.** Outline a detail map’s extent on the overview map. A grid overview could show selected cell values in a table. Identify the selected range in both views.
- **Different groups, same encoding.** Repeat an hourly profile per branch. Align the time axis and fix the vertical scale to compare amounts. Independent scales can expose shape but make heights incomparable. Label any scale change.
- **Shared controls.** Two route diagrams can keep branch positions fixed across months. One sort control could reorder both branch lists. Synchronize navigation only where coordinates correspond.

## Divide the space or overlay marks

A region groups marks. A glyph combines several cues for one item. A panel contains a view with its own frame of reference.

One grouping key makes a strip of panels. With two keys, try a Trellis grid of branches by weekday. Keep empty combinations, label margins and place comparisons side by side. If nesting months makes each panel too small, offer a month selector with an optional reference month.

Try overlays for local differences and adjacent panels for whole patterns. Test both tasks on the smallest intended screen.

| Overlay | What to preserve | When to change it |
|---|---|---|
| Standing reference | Keep a labeled target line visible against the series. | If units differ, separate the panels or transform to a shared measure and explain it. |
| Map or line layers | Check label collisions, crossing lines, drawing order and the legibility of the background. | If readers lose a series at intersections, use direct labels or split the views. |
| Bundled links | Curves grouped by hierarchy can reveal traffic between districts. | Show unbundled edges for tracing a delivery. A shared curve gives no evidence of a shared physical route. |
| Reader-controlled layers | List active layers, retain the reference and provide a reset. | Keep essential evidence visible without a hover or a hidden switch. |

**Try it.** Select a branch with no hourly data. Then choose a busy branch and reorder the grid. Does the selection follow it? Does the same shade still mean the same count?

## Sources

- [Munzner’s multiple-view examples, including EDV, Cerebral and Improvise](https://www.cs.ubc.ca/~tmm/courses/547-17/slides/facet-ballotmaps-4x4.pdf#page=1)
- [Javed and Elmqvist on composing views](https://www.cs.au.dk/~elm/pdf/compvis.pdf#page=1) and [Holten on bundling hierarchical edges](https://doi.org/10.1109/TVCG.2006.147)
