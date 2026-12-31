"""A test piece for the HUB75 tube clamp: a piece of the coupler, and the clamp.

The piece is the end of the arm up of the corner coupler, cut out of the real one. So
the groove, the click and the notch for the tube are those of the coupler. They lie here
as they print: the coupler on its back, and the clamp on its side. Then try:

    Slide     the clamp slides down without force, and without play
    Click     it clicks at the bottom, and does not come up when you pull
    Release   it comes up when you bend the finger in the back away
    Tube      the clamp snaps on the tube, and holds it

First print `hub75_slide_test`, with five grooves. It tells how much room the slide
needs. This piece has the room of the couplers.

---
title: HUB75 tube clamp, test piece for the click
source: made here, from `corner_coupler.py` and `hub75_tube_clamp.py`
expected:
  solids: 2
  volume: 2341.1443
  minimum: [-1.75, -3, 0]
  maximum: [35.8, 9, 19.5]
  reason: >-
    Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.
"""

from cbf import Component, Plane, component
from corner_coupler import CLAMP_X, CornerCoupler
from hub75_tube_clamp import TubeClamp
from tube_clamp import CLAMP_ROOM

SIDE = 2.5  # what stays of the coupler, beside the room for the clamp
HALF_WIDTH = CLAMP_ROOM / 2 + SIDE


@component(name="Piece of the coupler", color="#b80d0a")
class ArmUp(CornerCoupler):
    """The end of the arm up, from Z = 0, with the place for the clamp."""

    def build(self):
        body = super().build()
        body = body.split(Plane.XY).positive
        body = body.split(Plane.YZ.offset(CLAMP_X - HALF_WIDTH)).positive
        return body.split(Plane.YZ.offset(CLAMP_X + HALF_WIDTH)).negative


with Component("Clamp test") as clamp_test:
    ArmUp(tube="receiver", marks=False)
    TubeClamp().rotate(z=90).at(x=35, y=3)

model = clamp_test
