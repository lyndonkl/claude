# What does one observation mean?

Use the smallest sample that distinguishes the interpretations. Ask the person who knows the records when their meaning cannot be inferred from the file.

## Before assigning axes

- Finish “Each row represents …” and “Each mark will represent …”. If they differ, name the grouping, join or calculation between them. A repeated branch total on every transaction will inflate the result when summed.
- A **key** identifies an item or cell. A **value** describes it. Test uniqueness at the claimed grain. A branch can key a directory row. In an hourly table, it may take branch, date and hour together.
- Separate given values from derived ones. Keep units, denominator, time zone, exclusions and treatment of missing records visible where they affect conclusions. For grouped rates, compare the ratio of totals with the unweighted mean of rates before deciding which matches the question.

## Which comparisons survive?

| Observation | Meaning | Valid design move |
|---|---|---|
| Branch 12 | Category, despite its digits | Match records by identity. A darker fill for 12 than for 6 would imply an order. |
| First, second, third | Ordinal | Sort or label places. A two-place change says nothing about the original gap. |
| 120 returns | Quantity with a meaningful zero | Compare differences and ratios over comparable intervals. |
| 20 °C | Quantity with an arbitrary zero | Compare differences. Twice the Celsius reading does not mean twice as warm. |
| Returns minus expected returns | Signed deviation | Center at zero and explain the reference. Raw volumes alone do not establish this midpoint. |
| Hour of day | Cyclic order | Keep 23:00 and 00:00 adjacent when the pattern crosses midnight. Use dated time for elapsed duration. |
| District, branch, shelf | Nested membership | Check the one-parent assumption. A branch shared by two programs can be counted twice. |

## Choose the relationships to preserve

A spreadsheet of deliveries can support several models. Use a **table** for branch totals, a **network** for transfers, a **tree** for unique parentage, or **geometry** for a route across real streets. A **field** describes values over a domain. Its grid or scattered samples determine what can be estimated between measurements. Link models with stable IDs when the reader needs more than one.

Distinguish event time, the period a value describes and the time the display updates. A static file can contain years of change. On a live feed, specify the window, late arrivals and whether a selected item stays selected after resorting.

## Worked check

East processed 80 returns in four staffed hours and West processed 100 in ten. West leads by total. East leads by returns per staffed hour, 20 to 10. Neither result identifies the busiest fifteen minutes. To assign a cart during a rush, ask for interval counts and capacity. If the file only contains daily totals, keep that question open.

Source material includes [Munzner on data abstraction](https://www.cs.ubc.ca/~tmm/courses/547-21/slides/week2-4x4.pdf#page=2) and [VTK on field representation](https://book.vtk.org/en/latest/VTKBook/05Chapter5.html).
