# HUB75 corner coupler right, tube receiver

The HUB75 corner coupler for the right, with a groove for a tube clamp.

It holds the corner of one panel, and hangs on a tube of the frame.
The shape is in `corner_coupler.py` of the left one, and the groove in `tube_clamp.py`.
There are three sizes. The clamp and the tube are the same in all of them.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube
    Tube rail       with a rail, on which a loose tube clamp slides
    Tube receiver   with a groove, in which a tube clamp clicks: this model

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 10,866.110 | 59.5 x 9 x 59.5 |  |
| SolidCraft | 1 | 10,866.113 | 59.5 x 9 x 59.5 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 10,866.113 | 59.5 x 9 x 59.5 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `tube_receiver_calculation.py`, without a CAD program, for Medium. It begins at the coupler of CBPF. See `design.md`. The chamfer around the back takes off 24.895, from `back_chamfer_calculation.py`.

- Model: [hub75_corner_coupler_right_tube_receiver.py](hub75_corner_coupler_right_tube_receiver.py)
- Design: `hub75_frame_coupler`, variant Corner right Tube receiver with its rear pattern, in the CBPF catalog
- All models: [overview](../README.md)
