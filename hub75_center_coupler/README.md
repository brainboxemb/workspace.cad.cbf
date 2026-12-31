# HUB75 center coupler

The HUB75 center coupler in three sizes, from which you choose in the CAD program.

It joins four panels in the middle of a display. The shape is in `center_coupler.py`.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 17,566.559 | 80 x 9 x 80 |  |
| SolidCraft | 1 | 17,566.559 | 80 x 9 x 80 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 17,566.600 | 80 x 9 x 80 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** For Medium, measured on the coupler of the CBPF catalog. The chamfer around the back takes off 35.148, from `back_chamfer_calculation.py`.

- Model: [hub75_center_coupler.py](hub75_center_coupler.py)
- Design: `hub75_frame_coupler`, variant Center, in the CBPF catalog
- All models: [overview](../README.md)
