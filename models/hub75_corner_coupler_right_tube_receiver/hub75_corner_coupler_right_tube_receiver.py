"""The HUB75 corner coupler for the right, with a groove for a tube clamp.

It holds the corner of one panel, and hangs on a tube of the frame.
The shape is in `corner_coupler.py` of the left one, and the groove in `tube_clamp.py`.
There are three sizes. The clamp and the tube are the same in all of them.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube
    Tube rail       with a rail, on which a loose tube clamp slides
    Tube receiver   with a groove, in which a tube clamp clicks: this model

---
title: HUB75 corner coupler right, tube receiver
source: >-
  `hub75_frame_coupler`, variant Corner right Tube receiver with its rear pattern, in
  the CBPF catalog
expected:
  solids: 1
  volume: 10891.0050
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    By hand, for Medium. The version of before had 11043.5690, which was calculated from
    the verification of the CBPF catalog. Its groove is filled again, 823.744 more, and
    the new groove with the window for the finger takes 1067.021. The finger with its
    nub is 90.360, its round foot 0.322, and a line of the ruler of which a slit takes
    the end 0.032.
"""

from cbf import Configuration, Configurations, Parameter
from corner_coupler import CornerCoupler

size = Parameter(80)  # twice the length of a long arm
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the cross
guide = Parameter(6)  # how far the guides go into the panel

model = Configurations(
    CornerCoupler(
        tube="receiver", right=True, size=size, wall=wall, base=base, guide=guide
    ),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
