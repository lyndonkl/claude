# Match the check to the claim

Choose the assumption most likely to change the design. A prototype can test interpretation before the team invests in rendering a large dataset. A claim about sustained use may require a working system.

| Where the assumption sits | Library example | What could overturn it |
|---|---|---|
| Domain situation | Shifting a cart will reduce the backlog. | Observe a shift or ask a coordinator. The constraint could be a slow elevator throughout the building. |
| Data and task | Returns per hour represent cart demand. | Replay a known busy hour. Oversize books, part-hour openings or a late import might reverse the ranking. |
| Encoding and interaction | Readers can spot a sustained overload and recover its duration. | Give a reader a known case with an isolated spike and a longer run. Check the chosen branch, duration and ability to clear a filter. |
| Algorithm | The displayed result stays correct and responsive at peak volume. | Compare with a small hand-computed fixture, then measure latency and resource use on representative and difficult inputs. Include tied, late and missing events. |

A failure at an earlier layer can undermine a later success. A fast query can calculate the wrong rate perfectly. A clear display can answer a question nobody needs. If implementation is fixed, identify the upstream assumptions it still depends on.

## Choose a test that distinguishes alternatives

Suppose branch A has hourly counts of 31, 12, 10 and B has 29, 29, 29. Both have capacity for 25 per hour. A has the highest single peak. B stays above capacity for three intervals. A daily total would obscure both the length of the run and the timing of the peak.

Compare a sorted peak list and an aligned hourly display using the same question and records. Ask for the branch with the longer overload and the evidence. Record the target answer, errors and time only if observed. If the design needs to work at a smaller size, repeat there with the same labels and tasks.

## What evidence does a study give?

A graph layout can be inspected for visible clusters. A comparison experiment can measure errors at different chart heights. Field use can reveal which patterns operators actually follow. Each supports a different claim. In a review, distinguish supplied evidence, inference and a proposed test. An unperformed check stays open.

See [Munzner’s nested model](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/), [her teaching examples of validation methods](https://www.cs.ubc.ca/~tmm/talks/vad/vadallslides-2021-4x4.pdf#page=3) and [the horizon chart experiment](https://idl.uw.edu/papers/horizon).
