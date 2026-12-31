"""The HUB75 edge coupler, with grooves for two tube clamps.

It joins two panels at the edge of the display, and hangs on a tube of the frame.
The shape is in `edge_coupler.py`, and the groove in `tube_clamp.py`.
There are three sizes. The clamp and the tube are the same in all of them.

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
  volume: 15119.2061
  minimum: [-40, -3, -40]
  maximum: [40, 6, 18]
  reason: >-
    By hand, for Medium. The version of before had 14353.7750, which was calculated from
    the verification of the CBPF catalog. The wall is wider, 547.449 more. The new
    grooves with the fingers take 312.193 more than the old ones. The wall is
    as high as the guides, without the room for the tube, 530.175 more.
"""

from cbf import Configuration, Configurations, Parameter
from edge_coupler import EdgeCoupler

size = Parameter(80)  # length of the lying arm, from end to end
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the T
guide = Parameter(6)  # how far the guides go into the panels

model = Configurations(
    EdgeCoupler(tube="receiver", size=size, wall=wall, base=base, guide=guide),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
