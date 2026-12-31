# Choose a network or hierarchy view

Ask what one link means. A monthly count of books sent between branches answers a different question from a timestamped journey of one book. Preserve sender, receiver, time window and the meaning of the weight. Decide whether repeated events can be combined.

## Work through the same transfers twice

Suppose North sent books to East and West. South sent books to East and West too. East sent books to Central.

### Which branches share destinations?

Put senders in rows and recipients in columns of an adjacency matrix. A filled cell records a transfer. If volume matters, encode counts with an ordered lightness ramp and give access to exact values.

| From / to | Central | East | North | South | West |
|---|---|---|---|---|---|
| Central | · | · | · | · | · |
| East | 1 | · | · | · | · |
| North | · | 1 | · | · | 1 |
| South | · | 1 | · | · | 1 |
| West | · | · | · | · | · |

Here 1 means at least one transfer and · means a known absence. Give unobserved cells a separate symbol. North and South have matching rows. Reading down East’s column answers the reverse question.

### Can I follow a route from North to Central?

Draw directed links. Highlight North → East → Central. A route through the monthly graph establishes connectivity. To show that one book made this trip, require matching item IDs and compatible timestamps.

## When the network grows

- Compare a path search and a shared-neighbor search at realistic density. A node-link drawing can favor tracing. A matrix removes crossings but may require scanning many empty cells. Prefer the view that supports the most important task.
- Reorder the matrix by group or similarity to expose blocks. Keep row and column order consistent when comparing opposite directions. Verify the result by reading the original IDs.
- A force-directed layout places connected nodes under competing attraction and separation. The sfdp algorithm lays out a coarse graph, then refines the layout at finer resolutions. Change the starting layout and inspect whether apparent clusters persist. Screen distance alone cannot establish physical proximity or community membership.

## When containment is the question

A district contains branches, and each branch owns shelves. Check that every nonroot object in a rooted tree has one parent and that no cycle exists. Use a tree diagram to trace ancestry. Shared ownership calls for explicit links or clearly identified repeated appearances.

For a treemap, let each shelf’s area encode its book count and nest shelves inside branches. Verify that child totals reconcile and that a shared collection is counted once. Add aligned values for close comparisons.

### Compare groupings

Taking a cue from GrouseFlocks, let readers explore more than one hierarchy over a network. Label the grouping rule and expose individual links on expansion. Try grouping the same branches by district and by delivery schedule. Check that a path between groups really connects the original endpoints. Two links may pass through different branches within the same group.

## Sources

[Munzner on graph layouts and alternative hierarchies](https://www.cs.ubc.ca/~tmm/courses/547-22/slides/week8-4x4.pdf#page=4) · [Ghoniem, Fekete and Castagliola’s graph reading study](https://iihm.imag.fr/blanch/teaching/infovis/readings/2004-Ghoniem-GraphReadability.pdf)
