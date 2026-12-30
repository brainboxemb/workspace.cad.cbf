"""The HUB75 edge coupler in three sizes, from which you choose in the CAD program.

It joins two panels at the edge of the display. The shape is in `edge_coupler.py`.

There are three kinds of edge coupler. This is the first one:

    Standard        with a ruler and measuring holes on the back: this model
    Tube rail       with two rails, on which a loose tube clamp slides: not made yet
    Tube receiver   with two grooves, into which a tube clamp slides: not made yet

---
title: HUB75 edge coupler, standard
source: "`hub75_frame_coupler`, variant Edge with its rear pattern, in the CBPF catalog"
waits_for_cbf:
  - >-
    The corners of the T are rounded on the solid, not in the drawing. In a drawing,
    SolidCraft can lose them when you go from Small to Medium.
not_here_yet:
  - "Tube rail: two rails on the back, on which a loose tube clamp slides."
  - "Tube receiver: two grooves on the back, into which a tube clamp slides."
expected:
  solids: 1
  volume: 11660.0970
  minimum: [-40, -3, -40]
  maximum: [40, 6, 3.855]
  reason: >-
    For Medium, 11659.3270 from the verification of the CBPF catalog. There the ruler
    also has lines on the very end of the arms, together 0.7699. Here it stops 4 mm
    before the end, as on the center coupler.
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
