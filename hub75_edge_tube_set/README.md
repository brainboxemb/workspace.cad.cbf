# SET: HUB75 edge coupler on a tube

The HUB75 edge coupler with its two clamps on a piece of tube.

This shows how the parts go together. The clamps are drawn as they sit on the tube, so
bent open a little. As they are printed, they are narrower than the tube.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 4 | 28,070.326 | 140 x 16.5 x 58 |  |
| SolidCraft | 4 | 28,070.319 | 140 x 16.5 x 58 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 4 | 28,070.339 | 140 x 16.5 x 58 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated: the parts in their own `design.md`, and the tube by hand. See `design.md`.

- Model: [hub75_edge_tube_set.py](hub75_edge_tube_set.py), which uses [hub75_tube_clamp.py](../hub75_tube_clamp/hub75_tube_clamp.py)
- Design: made here, from the models in this workspace
- All models: [overview](../README.md)
