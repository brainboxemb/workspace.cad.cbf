"""The HUB75 corner coupler for the right, in three sizes.

It holds the corner of one panel. You choose the size in the CAD program. The shape is
in `corner_coupler.py` of the left one, and this is its mirror image.

There are three kinds of corner coupler, each for the left and the right. This is the
first one:

    Standard        with a ruler and measuring holes on the back: this model
    Tube rail       with a rail, on which a loose tube clamp slides: not made yet
    Tube receiver   with a groove, into which a tube clamp slides: not made yet

---
title: HUB75 corner coupler right, standard
source: >-
  `hub75_frame_coupler`, variant Corner right with its rear pattern, in the CBPF catalog
waits_for_cbf:
  - >-
    The corners of the cross are rounded on the solid, not in the drawing. In a drawing,
    SolidCraft can lose them when you go from Small to Medium.
not_here_yet:
  - "Tube rail: a rail on the back, on which a loose tube clamp slides."
  - "Tube receiver: a groove on the back, into which a tube clamp slides."
expected:
  solids: 1
  volume: 12623.3370
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    For Medium, 12668.6534 from the verification of the CBPF catalog, and two things by
    hand. Here the four ends of the guides are round, as on the edge coupler. That takes
    45.446. And the ruler has no lines on the very end of the arms. That leaves 0.129.
"""

from cbf import Configuration, Configurations, Parameter
from corner_coupler import CornerCoupler

size = Parameter(80)  # twice the length of a long arm
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the cross
guide = Parameter(6)  # how far the guides go into the panel

model = Configurations(
    CornerCoupler(size=size, wall=wall, base=base, guide=guide, right=True),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
