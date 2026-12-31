# HUB75 tube clamp for the tube receiver

The loose clamp that holds a HUB75 coupler on a tube of 10 mm.

It snaps around the tube, and slides from above into a coupler of the kind Tube receiver
until it clicks. To take it off, bend the finger in the back of the coupler away
with a small screwdriver, in the opening above it. The slide and the click are in
`tube_clamp.py`, with those of the coupler. The slide is a `Dovetail` of CBF, which also
makes the groove in the coupler.

Print it on its side, without support. The ring and the slide are equally wide, so both
lie flat on the bed. Then the layers go around the ring, and it does not split when it
bends open.

Why it is made this way, and the calculations, are in `design.md`.

| SolidCraft | MitCAD |
| --- | --- |
| ![SolidCraft](solidcraft.png) | ![MitCAD](mitcad.png) |

| | Solids | Volume (mm³) | Size (mm) | Files |
| --- | --- | --- | --- | --- |
| Expected | 1 | 1,011.582 | 12 x 12.274 x 16 |  |
| SolidCraft | 1 | 1,011.582 | 12 x 12.274 x 16 | [commands](solidcraft.txt), [STEP](solidcraft.step) |
| MitCAD | 1 | 1,011.582 | 12 x 12.274 x 16 | [commands](mitcad.txt), [STEP](mitcad.step) |

**Where the expected values come from.** Calculated in `calculation.py`, without a CAD program. See `design.md`.

- Model: [hub75_tube_clamp.py](hub75_tube_clamp.py)
- Design: `hub75_tube_clamp`, variant Male, in the CBPF catalog, with a stronger slide
- All models: [overview](../README.md)
