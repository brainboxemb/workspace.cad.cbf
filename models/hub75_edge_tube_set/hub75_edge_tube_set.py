"""The HUB75 edge coupler with its two clamps on a piece of tube.

This shows how the parts go together. The clamps are drawn as they are printed, so they
are 0.4 mm narrower than the tube. On the tube they bend open.

---
title: "SET: HUB75 edge coupler on a tube"
source: made here, from the models in this workspace
expected:
  solids: 4
  volume: 28701.8778
  minimum: [-70, -3, -40]
  maximum: [70, 13.60122, 18]
  reason: >-
    The coupler and two clamps, each with the volume of its own model, and by hand a
    tube of 140 long.
"""

from cbf import Anchor, Axis, Component, Cylinder
from edge_coupler import CLAMP_X, EdgeCoupler
from hub75_tube_clamp import TubeClamp
from tube_clamp import TUBE, TUBE_Y, TUBE_Z

with Component("Edge coupler on a tube") as tube_set:
    EdgeCoupler(tube="receiver")
    TubeClamp().at(x=-CLAMP_X)
    TubeClamp().at(x=CLAMP_X)
    with Component("Tube", color="#8a8f98") as tube:
        Cylinder(d=TUBE, h=140, axis=Axis.X, anchor=Anchor.CENTER)
    tube.at(y=TUBE_Y, z=TUBE_Z)

model = tube_set
