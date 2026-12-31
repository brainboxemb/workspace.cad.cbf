"""The HUB75 edge coupler, with grooves for two tube clamps.

It joins two panels at the edge of the display, and hangs on a tube of the frame.
The shape is in `edge_coupler.py`, and the groove in `tube_clamp.py`.
There is one size, Medium, because the clamp and the tube have one size.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube
    Tube rail       with two rails, on which a loose tube clamp slides
    Tube receiver   with two grooves, in which a tube clamp clicks: this model

---
title: HUB75 edge coupler, tube receiver
source: >-
  `hub75_frame_coupler`, variant Edge Tube receiver with its rear pattern, in the
  CBPF catalog
expected:
  solids: 1
  volume: 15121.6823
  minimum: [-40, -3, -40]
  maximum: [40, 6, 18]
  reason: >-
    By hand, for Medium. The version of before had 14353.7750, which was calculated from
    the verification of the CBPF catalog. The wall is wider, 547.449 more. The new
    grooves with the fingers take 309.717 more than the old ones. The wall is
    as high as the guides, without the room for the tube, 530.175 more.
"""

from edge_coupler import EdgeCoupler

model = EdgeCoupler(tube="receiver")
