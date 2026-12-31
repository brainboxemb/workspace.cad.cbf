# Design of the right corner coupler

It is the mirror image of the left one, and in Small and Medium it has the same volume. See
[the design of the left coupler](../hub75_corner_coupler_left/design.md).

## The pin of the panel

On the back of the left panel is a pin, 5 beside the seam and 50 below the outside. That comes from the
CBPF model, and was not measured on a panel. Only Large is long enough to reach it, just at the end of
the arm down. So there is a hole of 3.7 for it. In Small and Medium the hole lies past the arm, and
takes nothing. In Large it takes 22.518, of which 0.524 was in the chamfer around the back already.

The left coupler does not have it, because there the panel is on the other side. The number comes from
[`coupler_calculation.py`](../hub75_coupler_shared/coupler_calculation.py).
