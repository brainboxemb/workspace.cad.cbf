"""The HUB75 corner coupler for the right, in three sizes.

It holds the corner of one panel. You choose the size in the CAD program. The shape is
in `corner_coupler.py` of the left one, and this is its mirror image.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube: this model
    Tube rail       with a rail, on which a loose tube clamp slides
    Tube receiver   with a groove, in which a tube clamp clicks

---
title: HUB75 corner coupler right, standard
source: >-
  `hub75_frame_coupler`, variant Corner right with its rear pattern, in the CBPF catalog
expected:
  solids: 1
  volume: 12604.1330
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    For Medium, 12668.6534 from the verification of the CBPF catalog, and three things
    by hand. Here the four ends of the guides are round, as on the edge coupler. That
    takes 45.446. The ruler has no lines on the very end of the arms: that leaves 0.129.
    And the room for the bushing does not cut into the outer wall: that leaves 5.691.
    The chamfer around the back takes off 24.895, from `back_chamfer_calculation.py`.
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
