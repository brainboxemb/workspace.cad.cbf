# HUB75 corner coupler right, standard

The HUB75 corner coupler for the right, in three sizes.

It holds the corner of one panel. You choose the size in the CAD program. The shape is
in `corner_coupler.py` of the left one, and this is its mirror image.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube: this model
    Tube rail       with a rail, on which a loose tube clamp slides
    Tube receiver   with a groove, in which a tube clamp clicks

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 12,604.133 | 59.5 x 9 x 59.5 |  |
| SolidCraft | 1 | 12,604.133 | 59.5 x 9 x 59.5 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 12,604.133 | 59.5 x 9 x 59.5 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** For Medium, 12668.6534 from the verification of the CBPF catalog, and three things by hand. Here the four ends of the guides are round, as on the edge coupler. That takes 45.446. The ruler has no lines on the very end of the arms: that leaves 0.129. And the room for the bushing does not cut into the outer wall: that leaves 5.691. The chamfer around the back takes off 24.895, from `back_chamfer_calculation.py`.

- Model: [hub75_corner_coupler_right.py](hub75_corner_coupler_right.py)
- Design: `hub75_frame_coupler`, variant Corner right with its rear pattern, in the CBPF catalog
- All models: [overview](../README.md)
