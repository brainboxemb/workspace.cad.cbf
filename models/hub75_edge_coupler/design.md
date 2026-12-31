# Design of the edge coupler

All sizes are in mm. The shape is that of the edge coupler in the CBPF catalog, with a chamfer around
the back.

## Choices

- **It prints on its back**, with a chamfer of 0.5 around it, as the
  [center coupler](../hub75_center_coupler/design.md).
- **The guide around the edge leans outward**, 0.1 for every millimeter, so that it finds the panel.
- **The guides go around the bushings** with a wall as thick as the guide. That wall sticks out a
  little below the lying arm.
- **In Small that wall is the end of the guide.** It has one round end. In CBPF a small sharp slit was
  left beside it.
- **The ruler stops 4 before the end of an arm.** In CBPF there were lines on the very end.

## The pin of the panel

On the back of the left panel is a pin, 5 beside the seam and 50 below the outside. That comes from the
CBPF model, and was not measured on a panel. Only Large is long enough to reach it, just at the end of
the arm down. So there is a hole of 3.7 for it. In Small and Medium the hole lies past the arm, and
takes nothing. In Large it takes 22.518, of which 0.524 was in the chamfer around the back already.

## Volume of Medium

| | |
| --- | --- |
| The coupler of CBPF, from its verification | 11659.327 |
| The lines on the very end of the arms, which are not here | + 0.770 |
| The chamfer around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 27.609 |
| **Together** | **11632.488** |

The volume of the hole for the pin comes from [`coupler_calculation.py`](../hub75_coupler_shared/coupler_calculation.py).
Small and Large were only compared between SolidCraft and MitCAD.

## Not checked

Nothing was printed, and the place of the pin was not measured on a panel.
