# HUB75 edge gauge

A gauge for the HUB75 edge coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it at the edge of the display, where two
panels meet, and look:

    Outside    the guide around the edge lies against both panels, without force
    Guides     they go into the bays, and lie against the ribs
    Corners    the round corners of the guides follow those of the bays
    Pins       both go into their bushing
    Screws     an M3 screw goes in straight; through the slots you see how far it is off
    Strip      the pin of the left panel comes through the hole at its end

Only a coupler in Large reaches that last pin. Its place comes from the CBPF catalog,
and was not measured on a panel. The strip shows whether it is right.

The rest is the coupler itself, but thin. See `coupler_gauge.py`.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 2,964.381 | 44 x 6 x 59.055 |  |
| SolidCraft | 1 | 2,964.407 | 44 x 6 x 59.055 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 2,964.417 | 44 x 6 x 59.055 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_edge_gauge.py](hub75_edge_gauge.py)
- Design: made here, from `edge_coupler.py`
- All models: [overview](../README.md)
