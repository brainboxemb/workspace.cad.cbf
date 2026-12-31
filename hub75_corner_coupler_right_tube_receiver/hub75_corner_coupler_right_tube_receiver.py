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
  volume: 10866.1104
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    Calculated in `tube_receiver_calculation.py`, without a CAD program, for Medium. It
    begins at the coupler of CBPF. See `design.md`. The chamfer around the back takes
    off 24.895, from `back_chamfer_calculation.py`.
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
