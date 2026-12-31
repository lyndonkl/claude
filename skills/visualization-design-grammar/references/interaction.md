# Choose what changes when the reader acts

Start with the next question a reader could ask. If everyone needs the same comparison, put it in sight. If the answer depends on a choice, describe the starting view, the action, its visible result and the way back.

## Worked example · Selecting a branch

On Saturday, North received 101 returns, West 100 and East 40. The reader chooses West. What do they expect to learn next?

| Question | Effect of choosing West | Evidence to keep |
|---|---|---|
| How close is West to the leader? | Outline and label West. | All three dots on the original count scale. North leads by one. |
| Which hours contributed to West’s total? | Reveal an hourly profile if those observations exist. | West’s name, date and total. Daily counts alone cannot identify a peak hour. |
| What share of West’s returns arrived before noon? | Filter to West and calculate the share from timed records. | The denominator of 100 and a clear filter control. Flag unknown times that could change the answer. |

Filtering out North hides the lead. Highlight West with an outline if fill already encodes amount. Across distant panels, route temporary connectors around labels and check for clutter with several selections.

## Specify the behavior that matters

- **Target.** A point might select one item or a bar a whole group. A brush selects a range. Label its boundaries and offer precise fields alongside dragging.
- **Persistence.** Decide whether a second selection replaces or extends the first. Follow stable IDs through sorting and updates. Indicate when a selected item leaves the view.
- **Ranking.** In a LineUp-style ranking, separate reordering rows from changing score weights. Show how a component contributes by aligning it across rows. Expose weights, units and ties when the score itself changes.
- **Feedback.** Acknowledge input immediately. During slow updates, label the old result and show pending work. Ignore stale replies. Consider previewing the range and calculating on confirmation.
- **Continuity.** Animate only when following an item helps. Keep before and after visible for precise comparisons. Offer a reduced-motion path and a stable endpoint.
- **Access and recovery.** Make essential details available by keyboard and touch. Distinguish undo, clear selection and restore view when they do different things.

## Navigate or inspect a cross-section

Show the visible extent and a way home. Snap to meaningful bounds, such as shifts, when free navigation makes alignment difficult.

| Operation | Example | Risk to explain |
|---|---|---|
| Geometric zoom | Enlarge a floor plan. | Larger symbols cannot reveal unrecorded details. |
| Semantic zoom | Replace a district total with individual branches. | The unit represented by a mark changes. Label the transition. |
| Slice | Fix the hour and floor to view temperatures by room position. | A different time or level can change the pattern. Show the fixed values. |
| Cut | Remove part of a building model to expose its interior. | Mark the artificial cut boundary. |
| Project | Flatten positions from several floors onto a plan. | Rooms above one another can overlap. Retain floor IDs. |

For a function with many inputs, HyperSlice uses paired dimensions around a shared focus. Vary two inputs per panel and hold the others at their selected values. Move the focus to see whether the apparent relationship is local.

**Try it.** Select West, sort, switch branches during an update and reset without a mouse. Check that West survives sorting, the latest request wins and reset restores all three branches.

## Sources

- [Tamara Munzner on manipulating a view](https://www.cs.ubc.ca/~tmm/courses/547-14/slides/manipulate-projections-4x4.pdf#page=1) and the [LineUp project](https://lineup.js.org/about.html)
- [Steinberger and colleagues on visual links](https://pubmed.ncbi.nlm.nih.gov/22034344/) and [Heer and Robertson on animated transitions](https://idl.uw.edu/papers/animated-transitions)
- [Van Wijk and van Liere on HyperSlice](https://homepages.cwi.nl/~robertl/papers/1993/viz93/paper.pdf#page=1)
