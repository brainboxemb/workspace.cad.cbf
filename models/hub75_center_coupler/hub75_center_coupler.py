"""The HUB75 center coupler in three sizes, from which you choose in the CAD program.

It joins four panels in the middle of a display. The shape is in `center_coupler.py`.

---
title: HUB75 center coupler
source: "`hub75_frame_coupler`, variant Center, in the CBPF catalog"
waits_for_cbf:
  - >-
    The measuring holes have a step in place of a tapered bottom. Their number follows
    the size of the coupler, and CBF can only do that for a drawing that you cut away.
  - >-
    The corners of the cross are rounded on the solid, not in the drawing. In a drawing,
    SolidCraft loses them when you go from Small to Medium.
expected:
  solids: 1
  volume: 17616.3677
  minimum: [-40, -3, -40]
  maximum: [40, 6, 40]
  reason: >-
    For Medium. The CBPF catalog measured 17601.7069 on the coupler with tapered holes.
    The step in each of the 16 holes leaves 0.9163 mm³ more, calculated by hand.
"""

from cbf import Configuration, Configurations, Parameter
from center_coupler import CenterCoupler

size = Parameter(80)  # length of each arm, from end to end
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the cross
guide = Parameter(6)  # how far the guides go into the panels

model = Configurations(
    CenterCoupler(size=size, wall=wall, base=base, guide=guide),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
