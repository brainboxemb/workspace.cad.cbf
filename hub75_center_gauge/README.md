# HUB75 center gauge

A gauge for the HUB75 center coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it where four panels meet, and look:

    Guides     they go into the bays without force, and lie against the ribs
    Corners    the round corners of the guides follow those of the bays
    Pins       both go into their bushing
    Screws     an M3 screw goes in straight; through the slots you see how far it is off

It is the coupler itself, but thin. See `coupler_gauge.py`.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 3,119.043 | 44 x 6 x 40 |  |
| SolidCraft | 1 | 3,119.040 | 44 x 6 x 40 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 3,119.040 | 44 x 6 x 40 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_center_gauge.py](hub75_center_gauge.py)
- Design: made here, from `center_coupler.py`
- All models: [overview](../README.md)
