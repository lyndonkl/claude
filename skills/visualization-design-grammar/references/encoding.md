# Derive a visual encoding

Try finishing “Each ___ stands for ___, and the reader can tell ___ by looking at ___.” If the explanation requires the reader to infer a relationship the data cannot support, change the design.

## Choose what a mark asserts

A point locates one observation. A line can join neighboring observations in a sequence or connect related items. An area occupies a region. An enclosing boundary can imply membership. A line through alphabetically sorted branches suggests continuity, so use separate points for unrelated branches. A gap in measurements needs an explicit missing-data treatment.

A channel is a property that varies, such as position, length, shape or color. Assign the easiest comparison to the most important question. Check meaning first and perceptual effectiveness second.

- **Which one?** Distinguish categories with labeled regions, hue or shape. A second cue can preserve recognition when color is unavailable. Motion can distinguish a changing item but competes for attention.
- **Which comes first?** Order rows or use a labeled ordered scale. Equally spaced ranks communicate place. The original numerical distances remain unknown.
- **How much?** Start with position on a shared scale for close comparisons. Separate scales require more work. Length from a common zero is useful for magnitude. Angle, area, depth, lightness and saturation can communicate broad patterns with less precision. For a consequential exact reading, give the number.

These preferences depend on task and display. Try discriminating the closest pair at the actual mark size. Vary one attribute while holding another fixed. If changing a symbol’s size makes the hue hard to identify, separate the cues. Check whether similarity, enclosure or proximity implies an unintended group.

## Worked example · the lead and the gap

North processed 101 returns, West 100 and East 40 during the same interval.

| Question | Candidate | What the reader should recover |
|---|---|---|
| Who placed second? | A sorted list with direct labels | West. It works even when only places are available. |
| Is the leader far ahead? | A dot per branch, named rows and horizontal position on a common count scale | North leads West by one. West leads East by sixty. Add labels so the closest pair can be read. |
| How large are the totals relative to zero? | Bars from zero with the same ordering | The top two totals are very similar. A shortened length baseline would inflate their difference. |

A useful coaching move is to hide the counts and ask which judgments survive. If the user asks why both a dot plot and a table could work, compare the need to see the overall pattern against the need for exact retrieval.

## Test the simpler alternative

A single list may suffice when a second axis adds no question. A grid can keep repeated observations visible together and spare the reader a series of tab changes. A third dimension can reveal genuine shape, but perspective alters apparent size, foreground objects hide others and tilted labels hinder reading. Try a planar view at the same resolution first.

For repeated daily curves, compare a stack of surfaces with a calendar showing groups of similar days plus representative lines. Keep individual days inspectable so a group average cannot conceal an exceptional afternoon. For repeated signals, separating overlapping traces into layers helps isolate a cycle. Realign them to judge timing.

See [Munzner on channels](https://www.cs.ubc.ca/~tmm/courses/547-25/slides/week3-4x4.pdf#page=7), [van Wijk and van Selow on calendar patterns](https://vanwijk.win.tue.nl/clv.pdf), and [the layered signal study](https://pure.etsmtl.ca/en/publications/a-layer-oriented-interface-for-visualizing-time-series-data-from-/).
