# HUB75 tube clamp, test piece for the slide

A test piece for the slide of the HUB75 tube clamp: one rail, and five grooves.

Print it first, with the printer and the material of the couplers, as it lies here. The
grooves are open at the top, as in a coupler that lies on its back. The rail lies on its
side, as the clamp does. That matters, because a printer is not equally exact in every
direction.

The grooves have the outline of the coupler, each with more room. The dots beside a
groove say which it is:

    1 dot    0.10 mm at every wall
    2 dots   0.15
    3 dots   0.20: what the couplers have now
    4 dots   0.25
    5 dots   0.30

Take the first groove in which the rail slides by hand without play.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 2 | 5,482.805 | 46 x 84 x 12 |  |
| SolidCraft | 2 | 5,482.805 | 46 x 84 x 12 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 2 | 5,482.805 | 46 x 84 x 12 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `tube_receiver_calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_slide_test.py](hub75_slide_test.py)
- Design: made here, with the slide of `tube_clamp.py`
- All models: [overview](../README.md)
