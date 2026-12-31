# Learn from an existing design

Choose the closest case. Ask what was observed, what was computed, what the reader is trying to do and which design choices make that possible. Change one assumption and see whether the same representation still works. When coaching, let the learner make the prediction before showing a worked comparison.

The six systems below are drawn from [Munzner’s case-study lecture](https://www.cs.ubc.ca/~tmm/courses/547-15/slides/casestudies-algebraic-4x4.pdf). The library exercises are new examples of applying their ideas.

## Discover a relationship in many variables

**Scagnostics.** Each pair of variables becomes an item described by properties of its scatterplot. A selection among those summaries leads back to the original pairs. This makes it possible to find unusual shapes across many plots without reading each one in turn.

*Try it.* A library tracks 12 measures per branch, giving 66 distinct pairs. One pair, visit duration and books borrowed, looks unusually curved. Check the raw points and sample size. A single unusual branch could drive the score. With just two measures, start with the scatterplot itself.

**VisDB.** A query produces relevance values for individual attributes and a combined match for each item. Dense colored pixels allow inspection of patterns across many results. Keep the ordering and correspondence between views clear.

*Try it.* A study room scores well on size and distance but has no projector. Show the component values behind the overall match. If a projector is required, filter for it before ranking. A short table may be enough for the remaining rooms.

**Hierarchical Clustering Explorer.** A clustered heatmap places similar profiles near each other. Feature rankings and linked distributions help examine what a cluster has in common. Maintaining identities across views lets the reader check the summary.

*Try it.* Group branches by hourly activity. Raw counts can group large branches together. Converting each hour to a fraction of the day reveals similarities in timing but hides total workload. Compare both views and inspect an individual profile before naming a group.

## Preserve meaning while exploring connections

**PivotGraph.** Choose attributes to group nodes and aggregate their links. Changing a grouping can expose a different comparison. The reader needs the original nodes and edge weights behind the summary.

*Try it.* Eighty books moved between two districts. One branch pair accounts for 78. Show this concentration on demand. If the question concerns a particular book’s path, inspect the transfer events and their times.

**InterRing.** Nested radial regions display a hierarchy. Expanding or distorting regions makes room to inspect or edit branches while keeping ancestors visible. Distinguish navigation from an actual change in membership.

*Try it.* Expand gardening to see its shelf labels. Check whether the reader can tell the collection count stayed fixed. Compare sizes in the undistorted view or a sorted list. Test moving a shelf separately from zooming into one.

**Constellation.** Paths connect word senses and definitions. Position, enclosure and linking convey different information, including the plausibility of a path. Replacing the layout with a generic force simulation can lose that meaning.

*Try it.* Trace “bank” from a sentence about a river to two possible senses. If the horizontal axis represents a computed score, label its meaning and derivation. If no score exists, show the alternatives as labeled paths without inventing confidence.

## Pick a check that matches the claim

A persuasive example can still leave a key question unanswered. Use the following prompts when reviewing a proposed evaluation.

| Case | What to investigate | What needs separate evidence |
|---|---|---|
| Genealogy | Follow a person who participates in two family branches. | Whether real readers can recognize repeated identities. |
| MatrixExplorer | Compare the same relation in a matrix and a link diagram. | Whether tasks drawn from interviews are representative and feasible at the target size. |
| Flow map | Recover a small destination from bundled routes. | Whether route clarity also preserves volume estimates. |
| LiveRAC | Trace one unusual series across a large overview and detail. | How often the view supports decisions in actual use. |
| LinLog | Check whether apparent groups persist under a different layout. | Whether the groups make sense to a practitioner. |
| Horizon charts | Hold the task fixed while varying height and layers. | Whether timing and error results transfer to another task or device. |

Use these as proposed checks. For actual study designs, see [Munzner on nested validation](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/), [flow map layout](https://graphics.stanford.edu/papers/flow_map_layout/) and [the horizon chart experiment](https://idl.uw.edu/papers/horizon).
