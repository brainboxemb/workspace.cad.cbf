# HUB75 corner gauge

A gauge for the HUB75 corner coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it on the corner of the display that the left
coupler is for, and look:

    Outside    the two guides around the panel lie against it, without force
    Guides     they go into the bays, and lie against the ribs
    Corners    the round corner of the guide follows that of the bay
    Pin        it goes into its bushing
    Screw      an M3 screw goes in straight; through the slots you see how far it is off

For the other corner, print the mirror image. It is the coupler itself, but thin. See
`coupler_gauge.py`.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 1,672.427 | 25 x 6 x 33 |  |
| SolidCraft | 1 | 1,672.439 | 25 x 6 x 33 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 1,672.439 | 25 x 6 x 33 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_corner_gauge.py](hub75_corner_gauge.py)
- Design: made here, from `corner_coupler.py`
- All models: [overview](../README.md)
