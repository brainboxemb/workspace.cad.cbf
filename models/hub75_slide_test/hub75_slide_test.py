"""A test piece for the slide of the HUB75 tube clamp: one rail, and five grooves.

Print it first, with the printer and the material of the couplers. The grooves have the
outline of the coupler, each with more room. The dots beside a groove say which it is:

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
  volume: 5628.0060
  minimum: [-6, -50.5, -6]
  maximum: [40, 48.5, 4.05]
  reason: >-
    By hand: the block of 12 x 99 x 6, minus the outlines of the five grooves over 12
    and 15 dots of 0.5 deep, 3591.006. The rail with its plate is 2037.000.
"""

from cbf import Anchor, Box, Component, Cylinder, Linear
from cbf.helpers import half
from tube_clamp import RECEIVER, receiver_slide

LENGTH = 12
PITCH = 19  # from groove to groove
HEIGHT = 6
DOT_X, DOT_PITCH = -4, 2


def grooved(clearance, dots):
    """What to cut away for one groove, and for the dots in front of it."""
    groove = receiver_slide(clearance).groove(LENGTH + 2)
    dot = Cylinder(d=1.2, h=1, anchor=Anchor.CENTER).at(x=DOT_X, y=-half(PITCH))
    return groove + dot.pattern(Linear(dots, x=DOT_PITCH))


with Component("Slide test") as model:
    with Component("Grooves", color="#b80d0a"):
        block = Box(LENGTH, 5 * PITCH + 4, HEIGHT, anchor=Anchor.TOP).at(y=-1)
        block = block - grooved(0.10, dots=1).move(y=-2 * PITCH)
        block = block - grooved(0.15, dots=2).move(y=-PITCH)
        block = block - grooved(0.20, dots=3)
        block = block - grooved(0.25, dots=4).move(y=PITCH)
        block - grooved(0.30, dots=5).move(y=2 * PITCH)
    with Component("Rail", color="#d8d8d8") as rail:
        Box(20, 12, 4, anchor=Anchor.TOP) + RECEIVER.rail(20)
    rail.at(x=30)
