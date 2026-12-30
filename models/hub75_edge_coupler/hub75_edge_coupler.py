"""The HUB75 edge coupler in three sizes, from which you choose in the CAD program.

It joins two panels at the edge of the display. The shape is in `edge_coupler.py`.

---
title: HUB75 edge coupler
source: "`hub75_frame_coupler`, variant Edge, in the CBPF catalog"
waits_for_cbf:
  - >-
    The corners of the T are rounded on the solid, not in the drawing. In a drawing,
    SolidCraft can lose them when you go from Small to Medium.
not_here_yet:
  - The ruler and the measuring holes on the back, which the center coupler has.
  - The variants that hold a tube of the frame, with a rail or with a receiver.
expected:
  solids: 1
  volume: 11788.3686
  minimum: [-40, -3, -40]
  maximum: [40, 6, 3.855]
  reason: For Medium, from the verification of the CBPF catalog.
"""

from cbf import Configuration, Configurations, Parameter
from edge_coupler import EdgeCoupler

size = Parameter(80)  # length of the lying arm, from end to end
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the T
guide = Parameter(6)  # how far the guides go into the panels

model = Configurations(
    EdgeCoupler(size=size, wall=wall, base=base, guide=guide),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
