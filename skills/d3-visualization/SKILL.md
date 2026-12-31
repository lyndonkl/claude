---
name: d3-visualization
description: Builds and updates D3.js visualizations with data joins, scales, layouts and interactions. Use for implementation, debugging or a D3 code example when the display is specified.
---

# D3.js visualization

Start from the requested behavior, existing runtime and code, one representative record and the intended mapping from data to marks. Preserve an approved design. If a missing choice would change what the chart claims, ask about that choice or state a reversible assumption. When the question is how to choose a display, use `visualization-design-grammar` if available before writing code.

## Open the relevant resource

| Need | Reference |
|---|---|
| Setup, loading D3 or a first chart | [Getting started](resources/getting-started.md) |
| A complete bar, line, scatter, network, hierarchy, map or update example | [Worked implementations](resources/workflows.md) |
| DOM selections, stable keys, enter, update and exit | [Selections and data joins](resources/selections-datajoins.md) |
| Domains, ranges, color, dates, ticks and formatting | [Scales and axes](resources/scales-axes.md) |
| Paths, lines, areas, arcs and stacking | [Shapes and layouts](resources/shapes-layouts.md) |
| Force simulation, hierarchy, geographic projection or chord diagram | [Advanced layouts](resources/advanced-layouts.md) |
| Transitions, zoom, pan, drag, brushes or event handling | [Interactions](resources/transitions-interactions.md) |
| A reusable chart, tooltip or control snippet | [Common patterns](resources/common-patterns.md) |

Read only the material needed for the current change. Match the project's D3 version, module system, renderer and available packages. For a snippet, state the assumed imports and container. A reference example does not require installing packages or changing the user's environment.

## Implement the mapping

- **New chart.** Parse numbers and dates, distinguish zero from missing values and size the plotting area inside the margins. Choose scales for the quantities, categories and time intervals. Bind the correct unit of observation to each mark. Label axes and preserve gaps in a line where observations are absent.
- **An update.** Use a [stable key](https://d3js.org/d3-selection/joining) when identity must survive sorting or filtering. Update marks, axes and selected IDs together. Keep domains fixed for direct comparisons unless rescaling is intentional and visible. Test adding, removing and reordering records.
- **A computed layout.** Check the input shape. Resolve [force link IDs](https://d3js.org/d3-force/link#link_id) against node IDs, update positions on ticks and stop unused simulations. For a [treemap](https://d3js.org/d3-hierarchy/treemap), sum leaf values before layout and avoid counting parent totals twice. For maps verify coordinates, projection and fit before drawing paths.
- **Interaction.** Define the result of a gesture and how to undo it. Offer keyboard access to essential details, a reduced-motion path and a readable text alternative. Avoid encoding meaning with color alone.

## Deliver and check

Return the requested code or change with the expected input fields, integration point and a concrete check. Inspect empty, tied or missing data and the intended display size where possible. Measure the actual workload before changing renderers or aggregating away detail. Respect the caller's execution and file boundaries. Report unrun checks and unavailable dependencies explicitly.
