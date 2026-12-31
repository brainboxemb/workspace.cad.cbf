"""A test piece for the slide of the HUB75 tube clamp: one rail, and five grooves.

Print it first, with the printer and the material of the couplers, as it lies here. The
grooves are open at the top, as in a coupler that lies on its back. The rail lies on its
side, as the clamp does. That matters, because a printer is not equally exact in every
direction.

The grooves have the outline of the coupler, each with more room. The dots beside a
groove say which it is:

    1 dot    0.10 mm at every wall
    2 dots   0.15
    3 dots   0.20: what the couplers have now
    4 dots   0.25
    5 dots   0.30

Take the first groove in which the rail slides by hand without play.

---
title: HUB75 tube clamp, test piece for the slide
source: made here, with the slide of `tube_clamp.py`
expected:
  solids: 2
  volume: 5484.4510
  minimum: [-6, -43, -6]
  maximum: [40, 41, 6]
  reason: >-
    By hand: the block of 12 x 84 x 6, minus the outlines of the five grooves over 12
    and 15 dots of 0.5 deep, 3823.513. The rail with its plate is 1660.938.
"""

from cbf import Anchor, Box, Component, Cylinder, Linear
from cbf.helpers import half
from tube_clamp import CLEARANCE, clamp_slide, receiver_dovetail

LENGTH = 12
PITCH = 16  # from groove to groove
HEIGHT = 6
DOT_X, DOT_PITCH = -4, 2


def grooved(clearance, dots):
    """What to cut away for one groove, and for the dots in front of it."""
    groove = receiver_dovetail(clearance).groove(LENGTH + 2)
    # As in a coupler: the edges are a little lower than the plate of the clamp.
    groove = groove.move(z=CLEARANCE)
    dot = Cylinder(d=1.2, h=1, anchor=Anchor.CENTER).at(x=DOT_X, y=-half(PITCH))
    return groove + dot.pattern(Linear(dots, x=DOT_PITCH))


with Component("Slide test") as slide_test:
    with Component("Grooves", color="#b80d0a"):
        block = Box(LENGTH, 5 * PITCH + 4, HEIGHT, anchor=Anchor.TOP).at(y=-1)
        block = block - grooved(0.10, dots=1).move(y=-2 * PITCH)
        block = block - grooved(0.15, dots=2).move(y=-PITCH)
        block = block - grooved(0.20, dots=3)
        block = block - grooved(0.25, dots=4).move(y=PITCH)
        block - grooved(0.30, dots=5).move(y=2 * PITCH)
    with Component("Rail", color="#d8d8d8") as rail:
        clamp_slide(20, back=4).rotate(x=90)
    rail.at(x=30)

model = slide_test
