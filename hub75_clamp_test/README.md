# HUB75 tube clamp, test piece for the click

A test piece for the HUB75 tube clamp: a piece of the coupler, and the clamp.

The piece is the end of the arm up of the corner coupler, cut out of the real one. So
the groove, the click and the notch for the tube are those of the coupler. They lie here
as they print: the coupler on its back, and the clamp on its side. Then try:

    Slide     the clamp slides down without force, and without play
    Click     it clicks at the bottom, and does not come up when you pull
    Release   it comes up when you bend the finger in the back away
    Tube      the clamp snaps on the tube, and holds it

First print `hub75_slide_test`, with five grooves. It tells how much room the slide
needs. This piece has the room of the couplers.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 2 | 2,341.144 | 37.55 x 12 x 19.5 |  |
| SolidCraft | 2 | 2,341.123 | 37.55 x 12 x 19.5 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 2 | 2,341.123 | 37.55 x 12 x 19.5 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_clamp_test.py](hub75_clamp_test.py), which uses [hub75_tube_clamp.py](../hub75_tube_clamp/hub75_tube_clamp.py)
- Design: made here, from `corner_coupler.py` and `hub75_tube_clamp.py`
- All models: [overview](../README.md)
