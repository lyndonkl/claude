# Decide when location matters

Ask which conclusion would change if the locations moved. A ranking of library returns does not depend on where the branches sit on the page. A search for adjacent service areas depends on their actual boundaries.

## Choose what must survive a map

| Question | Spatial choice | Risk to inspect |
|---|---|---|
| Where can I return a book? | Branch points and accessible routes | A straight line can cross a river without a bridge. |
| Which branches have the most returns? | Symbols sized by total at the branches, plus an aligned list for close values | A large service polygon attracts attention even when its total is small. |
| Where are returns frequent relative to membership? | A choropleth shading districts by returns per active member over the same period | Numerator and denominator must describe the same population and period. Mark missing or zero denominators separately. |

State what the projection preserves. An equal-area projection supports comparisons of geographic footprint. For route distances, compute the path length in suitable units. Check whether small areas and labels remain legible at the intended scale.

**Example.** One district records 600 returns from 300 active members and another records 400 from 100. The first handles more returns. The second records four returns per member compared with two. Ask which question justifies the shading.

## Separate geometry from a sampled field

A reading room’s walls define geometry. A thermometer gives a sample at a point. Filling the gaps between samples requires an interpolation rule. Show sensor locations, spacing, units and time. Mark unsupported areas, especially across walls.

If the data arrive on a grid, check whether values belong to points or cells. Preserve uneven spacing and the connectivity of irregular meshes. A smooth outline derived from a threshold can move when the interpolation changes.

### One value per location

- Use contours to connect equal values. On a terrain map, close lines indicate steeper slopes when the contour interval and map scale stay fixed.
- In a room sampled at several heights, a 3D isosurface can show whether a warm region extends through several levels. Vary the threshold and watch which components split or merge. Compare with labeled horizontal slices and check values at the actual sensors.
- Volume rendering combines color and opacity along each viewing ray. Vary opacity with temperature and local gradient to reveal a boundary. Record these settings and check whether foreground samples hide the interior.

Use 3D when shape or depth matters. Rotate the view to find hidden surfaces, watch for distant objects appearing smaller and keep labels horizontal. If a flat section answers the question, use it.

### Direction and magnitude

For airflow, first decide whether the reader needs local speed, direction, a path or a circulating region.

- Use arrows for local vectors. If all arrows have equal length, provide another cue for speed. Texture can reveal orientation but leave the direction of travel ambiguous.
- A streamline follows a field at a single instant. To predict a moving particle’s path through changing air, use time-varying measurements. Vary starting points and inspect individual lines before grouping similar paths.
- To mark a vortex, explain the detection rule and retain the original field for inspection.

### Variation across directions

For repeated airflow measurements, a covariance tensor describes how fluctuations spread along different axes. Draw an ellipsoid aligned to its principal directions with radii proportional to the square roots of the eigenvalues. Nearly equal radii leave the corresponding directions hard to distinguish. Keep a separate arrow if mean airflow also matters.

## Sources

[Munzner on spatial fields](https://www.cs.ubc.ca/~tmm/courses/547-14/slides/spatial-flowradar-4x4.pdf) · [VTK on samples and cells](https://book.vtk.org/en/latest/VTKBook/05Chapter5.html) · [VTK on field visualization](https://book.vtk.org/en/latest/VTKBook/06Chapter6.html) · [VTK on volume rendering](https://book.vtk.org/en/latest/VTKBook/07Chapter7.html)
