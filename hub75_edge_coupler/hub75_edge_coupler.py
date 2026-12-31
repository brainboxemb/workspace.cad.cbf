"""The HUB75 edge coupler in three sizes, from which you choose in the CAD program.

It joins two panels at the edge of the display. The shape is in `edge_coupler.py`.

There are three kinds of edge coupler:

    Standard        with nothing to hold a tube: this model
    Tube rail       with two rails, on which a loose tube clamp slides
    Tube receiver   with two grooves, in which a tube clamp clicks

---
title: HUB75 edge coupler, standard
source: "`hub75_frame_coupler`, variant Edge with its rear pattern, in the CBPF catalog"
expected:
  solids: 1
  volume: 11632.4880
  minimum: [-40, -3, -40]
  maximum: [40, 6, 3.855]
  reason: >-
    For Medium, 11659.3270 from the verification of the CBPF catalog. There the ruler
    also has lines on the very end of the arms, together 0.7699. Here it stops 4 mm
    before the end, as on the center coupler. The chamfer around the back takes off
    27.609, from `back_chamfer_calculation.py`.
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
