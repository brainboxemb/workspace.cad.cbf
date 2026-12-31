# Design of the corner coupler with a tube receiver

All sizes are in mm. The numbers come from
[`tube_receiver_calculation.py`](../hub75_coupler_shared/tube_receiver_calculation.py), which you
can run with plain Python. Nothing here was measured on a print yet. The right coupler is the
mirror image, and the [edge coupler](../hub75_edge_coupler_tube_receiver/design.md) has the same
slide and click.

## The slide

- The clamp has 0.2 of room at every wall. That number is `CLEARANCE` in `tube_clamp.py`. The
  [test piece](../hub75_slide_test/design.md) shows whether it is right for your printer.
- The edges that hold the clamp stick out 1.2, and are 1.1 thick at the tip. In the CBPF model that
  was 0.65 and 0.3.
- The slide is as wide as the ring of the clamp, 12, because the clamp prints on its side.
- Every corner is round with 0.3, because a sharp inner corner is where a part breaks.

## The click

A finger in the back has a nub that goes 0.6 into the clamp. It stands in a window, so above it the
back goes on and the groove is closed. In the opening of 1.5 above it, you bend it back with a small
screwdriver.

The stretch of a straight finger is `1.5 x thickness x 0.6 / length^2`, with 8.7 from its foot to
the nub:

| Size | Thickness | Stretch |
| --- | --- | --- |
| Small | 0.8 | 0.95 % |
| Medium and Large | 1 | 1.19 % |

A thicker or shorter finger stretches more: with 1.2 it is 1.43 %. That should be fine for PETG, and
is a lot for PLA.

## The sizes

The clamp and the tube are the same in all sizes. In Small the back behind the slide is only 1.0. In
Large the guides come past the middle of the tube, so the room for the tube goes straight on to the
front.

## Volume of Medium

| | |
| --- | --- |
| The coupler of CBPF, calculated from its verification | 11043.569 |
| Its groove, filled again | + 823.744 |
| The new groove | - 861.821 |
| The window for the finger | - 205.200 |
| The finger, with its nub and round foot | + 90.682 |
| The end of a line of the ruler that lies in a slit | + 0.032 |
| The chamfer of 0.5 around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 24.895 |
| **Together** | **10866.110** |

Small and Large were only compared between SolidCraft and MitCAD.
