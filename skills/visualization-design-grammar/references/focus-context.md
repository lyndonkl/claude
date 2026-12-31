# Inspect detail while keeping landmarks visible

Ask which surrounding information a reader needs while inspecting one item. A landmark might be the route back to a parent category, the current position on a map or a value used for comparison. The answer determines which parts of the display can change.

## Worked example · Enlarge one collection

A library treemap gives each collection an area proportional to its book count. The reader wants to read the names inside the small gardening collection without losing sight of the district.

- **Find a title.** Enlarge gardening in place and preserve its parent label and neighboring categories. Mark the magnified region and show how to reset it.
- **Compare collection sizes.** Keep the original proportional overview visible and outline gardening. Put its titles and counts in an adjacent panel. Use a common scale for comparing counts.
- **Follow a location.** For a shelf map, retain the aisle number and two neighboring shelves while the reader inspects a label. Make the selected shelf reachable by name.

If gardening appears to hold twice as many books after magnification, ask what actually changed. Only the space assigned to it changed. A proportional area comparison requires the original scale.

## Choose how to keep context

| Technique | Benefit | Cost and recovery |
|---|---|---|
| Zoom or pan | A single detailed view can use the whole screen. | Surroundings leave the frame. Keep a location trail and a way home. |
| Overview plus detail | Both scales stay visible. An outline connects the detail to its source. | Costs panel space and requires matching the item across views. Keep the same name and ID. |
| Elision | A degree-of-interest tree can keep the selected path and collapse distant siblings. | Show how many children are hidden and offer expansion. A collapsed node can look like a leaf. |
| Superimposed lens | A movable layer can expose shelf codes over the same part of a map. | It covers what lies underneath. Offer a way to pin, move or dismiss it with keyboard and touch controls. |
| Distortion | A region gains space while distant landmarks remain visible in the same frame. | Screen distances and areas can lose their original meaning. Supply an undistorted view for measurement. |

## If the design changes local scale

Name the relationship that must survive the transformation. Then choose the smallest change that preserves it.

- **Perspective** makes nearby objects look larger. Use it only if depth helps the task. Check whether foreground objects hide a shelf or make a small category look important.
- **Fisheye** magnifies a neighborhood and compresses the edges. Track a target as it crosses the transition. A moving lens can make the target hard to acquire.
- **Hyperbolic trees** move a chosen neighborhood toward the center while distant branches shrink near the rim. Trace ancestry using links. Avoid reading distance as similarity.
- **Stretch and squish** gives space to one or more regions inside fixed borders. Check that compressed siblings still have a visible location and a way to expand them.
- **Nonlinear magnification** varies the scale across the view. With multiple regions of interest, check how their magnified areas interfere and whether the original geometry can be recovered.

**Try it.** Compare the proposed view with an undistorted overview and a separate detail panel. Ask a reader to find the selected title, identify its parent, compare two quantities and return to the starting point. Track navigation errors and quantity errors separately. Faster navigation may still come at the cost of a wrong comparison.

## Sources

- [Munzner on embedding details and TreeJuxtaposer](https://www.cs.ubc.ca/~tmm/courses/547-15/slides/embed-tj-4x4.pdf#page=1) and [Heer and Card on degree-of-interest trees](https://idl.uw.edu/papers/doitrees-revisited)
- [Bier and colleagues on movable lenses](https://www.billbuxton.com/tgml93.html), [hyperbolic browsing](https://www.sciencedirect.com/science/article/abs/pii/S1045926X96900038) and [nonlinear magnification](https://legacy.cs.indiana.edu/ftp/techreports/TR478.pdf#page=1)
- [Cockburn, Karlson and Bederson on overview, zoom and focus techniques](https://www.microsoft.com/en-us/research/publication/a-review-of-overviewdetail-zooming-and-focuscontext-interfaces/)
