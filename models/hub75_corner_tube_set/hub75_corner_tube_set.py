"""The left HUB75 corner coupler with its clamp on a piece of tube.

This shows how the parts go together. The clamp is drawn as it is printed, so it is
0.4 mm narrower than the tube. On the tube it bends open.

---
title: "SET: HUB75 corner coupler on a tube"
source: made here, from the models in this workspace
expected:
  solids: 3
  volume: 20037.2972
  minimum: [-20, -3, -40]
  maximum: [80, 13.60122, 19.5]
  reason: >-
    The coupler and the clamp, each with the volume of its own model, and by hand a
    tube of 100 long.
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
from corner_coupler import CLAMP_X, CornerCoupler
from hub75_tube_clamp import TubeClamp
from tube_clamp import TUBE, TUBE_Y, TUBE_Z

size = Parameter(80)  # twice the length of a long arm
wall = Parameter(4)  # thickness of the guides
base = Parameter(3)  # thickness of the cross
guide = Parameter(6)  # how far the guides go into the panel

with Component("Corner coupler on a tube") as tube_set:
    CornerCoupler(tube="receiver", size=size, wall=wall, base=base, guide=guide)
    TubeClamp().at(x=CLAMP_X)
    with Component("Tube", color="#8a8f98") as tube:
        Cylinder(d=TUBE, h=100, axis=Axis.X, anchor=Anchor.CENTER)
    tube.at(x=30, y=TUBE_Y, z=TUBE_Z)

model = Configurations(
    tube_set,
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
