# HUB75 edge coupler, standard

The HUB75 edge coupler in three sizes, from which you choose in the CAD program.

It joins two panels at the edge of the display. The shape is in `edge_coupler.py`.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube: this model
    Tube rail       with two rails, on which a loose tube clamp slides
    Tube receiver   with two grooves, in which a tube clamp clicks

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 11,632.488 | 80 x 9 x 43.855 |  |
| SolidCraft | 1 | 11,632.488 | 80 x 9 x 43.855 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 11,632.508 | 80 x 9 x 43.855 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** For Medium, 11659.3270 from the verification of the CBPF catalog. There the ruler also has lines on the very end of the arms, together 0.7699. Here it stops 4 mm before the end, as on the center coupler. The chamfer around the back takes off 27.609, from `back_chamfer_calculation.py`.

- Model: [hub75_edge_coupler.py](hub75_edge_coupler.py)
- Design: `hub75_frame_coupler`, variant Edge with its rear pattern, in the CBPF catalog
- All models: [overview](../README.md)
