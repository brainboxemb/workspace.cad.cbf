# HUB75 edge coupler, tube receiver

The HUB75 edge coupler, with grooves for two tube clamps.

It joins two panels at the edge of the display, and hangs on a tube of the frame.
The shape is in `edge_coupler.py`, and the groove in `tube_clamp.py`.
There are three sizes. The clamp and the tube are the same in all of them.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube
    Tube rail       with two rails, on which a loose tube clamp slides
    Tube receiver   with two grooves, in which a tube clamp clicks: this model

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 15,088.374 | 80 x 9 x 58 |  |
| SolidCraft | 1 | 15,088.367 | 80 x 9 x 58 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 15,088.387 | 80 x 9 x 58 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `tube_receiver_calculation.py`, without a CAD program, for Medium. It begins at the coupler of CBPF. See `design.md`. The chamfer around the back takes off 30.834, from `back_chamfer_calculation.py`.

- Model: [hub75_edge_coupler_tube_receiver.py](hub75_edge_coupler_tube_receiver.py)
- Design: `hub75_frame_coupler`, variant Edge Tube receiver with its rear pattern, in the CBPF catalog
- All models: [overview](../README.md)
