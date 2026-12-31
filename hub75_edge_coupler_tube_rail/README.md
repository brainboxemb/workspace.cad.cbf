# HUB75 edge coupler, tube rail

The HUB75 edge coupler, with rails for two tube clamps.

It joins two panels at the edge of the display, and hangs on a tube of the frame.
The shape is in `edge_coupler.py`, and the rail in `tube_clamp.py`.
There is one size, Medium, because the clamp and the tube have one size.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube
    Tube rail       with two rails, on which a loose tube clamp slides: this model
    Tube receiver   with two grooves, in which a tube clamp clicks

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 14,969.274 | 80 x 9 x 58 |  |
| SolidCraft | 1 | 14,969.268 | 80 x 9 x 58 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 14,969.288 | 80 x 9 x 58 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** For Medium, 14759.0681 from the verification of the CBPF catalog, and by hand what is different here. The room for the clamps goes on through the guide, which takes 132.255. The wall has rounder sizes and lies closed on the guide: 12.180 less. The smaller end of the rails leaves 0.782, and the end lines of the ruler 0.770. The wall is as high as the guides, without the room for the tube: 383.714 more. The chamfer around the back takes off 30.625, from `back_chamfer_calculation.py`.

- Model: [hub75_edge_coupler_tube_rail.py](hub75_edge_coupler_tube_rail.py)
- Design: `hub75_frame_coupler`, variant Edge Tube rail with its rear pattern, in the CBPF catalog
- All models: [overview](../README.md)
