"""The HUB75 edge coupler, with grooves for two tube clamps.

It joins two panels at the edge of the display, and hangs on a tube of the frame.
The shape is in `edge_coupler.py`, and the groove in `tube_clamp.py`.
There is one size, Medium, because the clamp and the tube have one size.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube
    Tube rail       with two rails, on which a loose tube clamp slides
    Tube receiver   with two grooves, into which a tube clamp slides: this model

---
title: HUB75 edge coupler, tube receiver
source: >-
  `hub75_frame_coupler`, variant Edge Tube receiver with its rear pattern, in the
  CBPF catalog
expected:
  solids: 1
  volume: 14353.7750
  minimum: [-40, -3, -40]
  maximum: [40, 6, 18]
  reason: >-
    For Medium, 14371.1098 from the verification of the CBPF catalog, and by hand what
    is different here. The wall has rounder sizes, lies closed on the guide, and the
    feet do not stick out of it: 31.478 less. The grooves are a `Dovetail`, and end at
    the floor of the room: 13.374 more. The end lines of the ruler leave 0.770.
"""

from edge_coupler import EdgeCoupler

model = EdgeCoupler(tube="receiver")
