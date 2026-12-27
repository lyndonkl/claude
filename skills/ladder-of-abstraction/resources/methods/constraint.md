# Trace the constraint

Use this when improving one step barely changes the final result. Define a finished unit and a time window. Check that every unit actually passes through the steps in the proposed order.

## Try it with a book drive

In a simplified steady hour, volunteers can sort 36 books, label 24 and shelve 30. Demand and supply exceed 36. Every book needs all three steps. Ignore startup time, rejects and interruptions for this first estimate.

| Change in isolation | Upper bound on books shelved per hour | Step to investigate |
|---|---:|---|
| Current capacities | 24 | Labeling |
| Double sorting to 72 | 24 | Labeling |
| Raise labeling to 32 | 30 | Shelving |

The smallest capacity limits this serial model. Watch where work waits and whether the next person runs out of material. Record finished books, queue sizes and idle time over comparable hours. If labels arrive in batches, the waiting pile just before delivery may mislead. Measure across a full cycle.

**Next move.** Try keeping labels available for one comparable period before adding another sorter. If throughput changes, locate the next limit. If only 18 books arrive an hour, the earlier capacity comparison cannot explain an output of 18.

The [Theory of Constraints worked example](https://www.leanproduction.com/theory-of-constraints/) illustrates how to identify a limiting step, use its available capacity and look again after improvement.
