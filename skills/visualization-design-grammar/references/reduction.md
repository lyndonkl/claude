# Decide what detail can disappear

Identify the claim a reader must still be able to check. Specify the original observation, the unit after reduction, what disappears and how to inspect the underlying evidence. If the source contains only totals, state which questions need finer records.

## Worked example · An average can hide the busiest hour

On Tuesday each branch starts with one empty cart holding up to 30 books. Staff empty it every hour. Each recorded return is one book. Assume all four hours are fully observed.

| Branch | Returns by hour | Total | Mean per hour | Peak |
|---|---|---:|---:|---:|
| West | 25, 25, 25, 25 | 100 | 25 | 25 |
| East | 10, 10, 10, 70 | 100 | 25 | 70 |

Which branch needs extra capacity? Totals and means suggest a tie. The hourly profiles show East exceeds capacity by 40 in the last interval. Mark 30 on a common scale and show the interval boundaries. If staff empty carts at irregular times, regroup by actual collection interval.

## Choose the operation

| Operation | Decision | Check |
|---|---|---|
| Filter items | Keep records satisfying a condition. State how missing values are handled. | Show active constraints, remaining count and denominator. With FilmFinder-style controls, let the reader relax one condition to investigate an empty result. |
| Filter attributes | Hide fields irrelevant to this task. Preserve IDs and units. | Let the reader restore fields. Hiding an axis on a DOSFA-style star glyph can conceal a distinction. |
| Aggregate items | Group by a key or interval and derive a count, rate or distribution. | Show group sizes and make individual cases inspectable where available. For a pooled rate, combine numerators and denominators before dividing. |
| Aggregate attributes | Derive fewer dimensions from a set of inputs. | State which relationships the transformation is meant to preserve and which original variables contributed. |

## Match the summary to the possible loss

- **Peaks.** Change histogram bin width and starting offset. A burst split across two bins can seem to vanish. Circular bins, as in SolarPlot, suit a repeating clock when the final and first intervals belong together.
- **Crowded point clouds.** Encode density per cell with a labeled scale. Inspect the sparse fringe separately so rare pairs remain visible.
- **Spread.** A boxplot shows the median and middle half. Explain the whisker rule and sample size. Show the distribution if two peaks matter. Check flagged observations before excluding any.
- **Grouped profiles.** Bands on parallel coordinates can summarize many similar paths. Expand one band and look for a subgroup moving in the opposite direction.
- **Spatial summaries.** Recompute using another plausible neighborhood boundary. For a geographically weighted boxplot, vary the distance over which nearby points influence the quartiles. Mark areas with weak coverage.

## Check an apparent cluster

When many variables obscure patterns, compare a projection against a simple pair of original attributes. Explain feature selection, scaling and similarity. Label axes only when their interpretation is known.

For example, a t-SNE view of library catalog descriptions puts a book about baking beside a book about ceramics. Check which features influenced the match. Both might discuss ovens. Compare neighbors in the original features, then vary the settings and random seed. A gap on the page cannot establish a calibrated distance between subjects. Count records directly to compare group sizes.

**Try it.** Trace East’s peak to the last interval. Filter to East and give the percentage of its returns in that hour. The answer is 70%. Across both branches, those same 70 books account for 35%.

## Sources

- [Munzner on filters, aggregation and projection](https://www.cs.ubc.ca/~tmm/courses/547-15/slides/reduce-glimmer-4x4.pdf#page=1) and [the SolarPlot project](https://www.cs.cmu.edu/~mei/solarplot.htm)
- [Brunsdon, Fotheringham and Charlton on geographic weighting](https://asu.elsevierpure.com/en/publications/geographically-weighted-summary-statistics-a-framework-for-locali/)
- [Wattenberg, Viégas and Johnson on interpreting t-SNE](https://distill.pub/2016/misread-tsne/)
