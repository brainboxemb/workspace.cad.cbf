# Design of the corner coupler

All sizes are in mm. The numbers come from
[`coupler_calculation.py`](../hub75_coupler_shared/coupler_calculation.py), which you can run
with plain Python. The [right coupler](../hub75_corner_coupler_right/design.md) is the mirror image.

## Choices

- **It prints on its back**, with a chamfer of 0.5 around it, as the
  [center coupler](../hub75_center_coupler/design.md).
- **The two guides around the panel lean outward**, 0.1 for every millimeter, so that they find it.
- **The outer wall goes on straight beside the bushing.** In CBPF the room for the bushing cuts 0.6
  into that wall.
- **The ends of the guides are round**, as on the edge coupler. In CBPF they are sharp.
- **The ruler stops 4 before the end of an arm.** In CBPF there were lines on the very end.

## Volume of Medium

| | |
| --- | --- |
| The coupler of CBPF, from its verification | 12668.653 |
| The round ends of the guides | - 45.446 |
| The outer wall beside the bushing | + 5.691 |
| The lines on the very end of the arms, which are not here | + 0.129 |
| The chamfer around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 24.895 |
| **Together** | **12604.133** |

Small and Large were only compared between SolidCraft and MitCAD.

## Not checked

Nothing was printed.
