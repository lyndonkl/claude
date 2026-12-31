# Choose color and other visual cues

Ask what a change in a mark should mean. Does a darker mark imply more, a different group, or a selection? Give each meaning a cue that readers can distinguish in context.

## Work through one dashboard

A branch manager wants to compare service desks, their satisfaction ranks and returns relative to capacity.

- Give desks labeled rows. If the same desk appears in another panel, use a consistent categorical hue or shape to aid recognition. Keep unrelated desks similar in emphasis.
- Sort by rank and show tied places explicitly. If a compact grid needs color, use ordered lightness steps and a labeled key. The difference in satisfaction scores remains unknown from rank alone.
- For returns minus capacity, choose a diverging scale centered at zero. Put a signed number on each side of the legend and label the unit and interval. Compare magnitudes on aligned axes when small differences matter.
- If the manager switches to raw counts, use a sequential lightness ramp. A neutral middle would imply a reference the counts do not supply.

### When does the busiest hour fall?

Clock time wraps around. Place 23:00 beside 00:00, or use a cyclic palette with a labeled reference. A light-to-dark progression creates a jump at the day boundary.

## Check whether a palette can carry the task

- Give the legend a domain, units, class boundaries and a treatment for missing values. Identify clipped values. Use the same mapping across panels when readers compare them.
- Hue separates color families. Saturation affects vividness. Luminance is measurable, while perceived lightness depends on surroundings. Equal RGB increments can yield uneven perceptual steps. Inspect a perceptually spaced ramp on the actual background and device.
- Transparent dots build up color where they overlap. Dense groups can saturate, and drawing order can change the resulting hue. Use explicit density bins when readers need comparable counts.
- For two variables, try separate aligned views first. If readers need joint categories, try a bivariate color grid. Ask them to locate a high-volume, low-capacity cell and decode another cell in reverse using the two-axis legend.

## Decide what another cue can express

| Cue | Use and test |
|---|---|
| Length | For a bar whose length represents a quantity, use a common zero. A dot on a labeled axis can expose small differences. |
| Area or volume | With counts of 25 and 100, proportional circles have a radius ratio of 1 to 2. Multiplying the radius by four makes the larger circle occupy sixteen times the area. For proportional spheres, radius varies with the cube root of the quantity. |
| Orientation or curvature | Show direction with an oriented mark. If a bend already routes a path around obstacles, encoding amount in the same bend is ambiguous. |
| Shape or texture | Distinct silhouettes or hatch patterns can identify groups. Denser stippling can suggest order. Test the smallest symbol at export size. |
| Motion | Brief movement can guide attention to a change. Keep a static indicator and a reduced-motion path so the change remains recoverable. |

## Check access

Remove the hues and inspect what remains. Can someone still tell which desk exceeded capacity? Supply labels, signs, shapes or patterns for essential distinctions and a text or table alternative for exact values.

Restore the colors, simulate color vision differences, inspect grayscale and test the task with the intended audience. Report which checks were actually performed.

**Check understanding.** Ask why the same high-volume desk could be below capacity today. A reader who can point to both the count and the capacity has decoded two separate quantities. If the display contains only a signed difference, explain what additional evidence is needed.

## Sources

[Munzner on color](https://www.cs.ubc.ca/~tmm/courses/547-14/slides/color-stone.pdf#page=9) · [ColorBrewer on scale semantics](https://colorbrewer2.org/learnmore/schemes.html) · [W3C on conveying meaning with color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
