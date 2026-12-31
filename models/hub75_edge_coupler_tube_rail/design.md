# Design of the edge coupler with a tube rail

All sizes are in mm. The numbers come from
[`coupler_calculation.py`](../hub75_coupler_shared/coupler_calculation.py), which you can run
with plain Python. What it has in common with the standard one is in
[the design of the edge coupler](../hub75_edge_coupler/design.md).

## Choices

- **The rail has the outline of CBPF**, so a clamp of CBPF fits. That was only checked on the screen:
  the smallest gap is 0.09.
- **The top of the rail is 0.18 smaller**, so that the clamp finds it. In CBPF that was a chamfer.
- **The room for the clamp goes on through the guide.** In CBPF a thin piece of the guide was left in
  front of it.
- **The wall is as high as the guides**, with a round notch for the tube. In CBPF it was a flat wall
  of 3.25 in front of the back.
- **There is only Medium**, and there is no click and no clamp in this workspace. The version with a
  [tube receiver](../hub75_edge_coupler_tube_receiver/design.md) has all three.

## Volume

| | |
| --- | --- |
| The coupler of CBPF, from its verification | 14759.068 |
| The room for the clamps, through the guide | - 132.255 |
| The wall, with rounder sizes and closed on the guide | - 12.180 |
| The smaller end of both rails | + 0.782 |
| The lines on the very end of the arms, which are not here | + 0.770 |
| The wall, as high as the guides | + 383.714 |
| The chamfer around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 30.625 |
| **Together** | **14969.274** |

The three small numbers, 12.180, 0.782 and 0.770, were calculated by hand when that was changed. They
are not in the program.

## Not checked

Nothing was printed.
