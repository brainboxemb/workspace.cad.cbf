"""The HUB75 edge coupler with its two clamps on a piece of tube.

This shows how the parts go together. The clamps are drawn as they sit on the tube, so
bent open a little. As they are printed, they are narrower than the tube.

---
title: "SET: HUB75 edge coupler on a tube"
source: made here, from the models in this workspace
expected:
  solids: 4
  volume: 28101.1597
  minimum: [-70, -3, -40]
  maximum: [70, 13.5, 18]
  reason: >-
    Calculated: the parts in their own `design.md`, and the tube by hand. See
    `design.md`.
"""

from cbf import (
    Anchor,
    Axis,
    Component,
    Configuration,
    Configurations,
    Cylinder,
    Parameter,
)
from edge_coupler import EdgeCoupler, clamp_x
from hub75_tube_clamp import TubeClamp
from tube_clamp import TUBE, TUBE_Y, TUBE_Z

size = Parameter(80)  # length of the lying arm, from end to end
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the T
guide = Parameter(6)  # how far the guides go into the panels

with Component("Edge coupler on a tube") as tube_set:
    EdgeCoupler(tube="receiver", size=size, wall=wall, base=base, guide=guide)
    TubeClamp(on_tube=True).at(x=-clamp_x(size))
    TubeClamp(on_tube=True).at(x=clamp_x(size))
    with Component("Tube", color="#8a8f98") as tube:
        Cylinder(d=TUBE, h=140, axis=Axis.X, anchor=Anchor.CENTER)
    tube.at(y=TUBE_Y, z=TUBE_Z)

model = Configurations(
    tube_set,
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
