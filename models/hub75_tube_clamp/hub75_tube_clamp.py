"""The loose clamp that holds a HUB75 coupler on a tube of 10 mm.

It snaps around the tube, and slides from above into a coupler of the kind Tube receiver
until it clicks. To take it off, bend the finger in the back of the coupler away
with a small screwdriver, in the opening above it. The slide and the click are in
`tube_clamp.py`, with those of the coupler. The slide is a `Dovetail` of CBF, which also
makes the groove in the coupler.

Print it on its side, without support. The ring and the slide are equally wide, so both
lie flat on the bed. Then the layers go around the ring, and it does not split when it
bends open.

---
title: HUB75 tube clamp for the tube receiver
source: "`hub75_tube_clamp`, variant Male, in the CBPF catalog, with a stronger slide"
expected:
  solids: 1
  volume: 1292.3106
  minimum: [-6, -0.8, 2]
  maximum: [6, 13.60122, 18]
  reason: >-
    By hand: three quarters of a ring with two round ends, 693.664, without what is
    behind the plate, 41.468. The plate is 192.000, of which 95.228 lies in the ring.
    The rail with its round corners is 560.750. The notch takes 17.408.
"""

from math import sqrt

from cbf import (
    Anchor,
    Box,
    Outline,
    Parameter,
    Plane,
    Sketch,
    component,
)
from cbf.helpers import half, midpoint
from tube_clamp import (
    CLAMP_BOTTOM,
    CLAMP_TOP,
    CLAMP_WIDTH,
    FINGER_GAP,
    FINGER_WIDTH,
    NUB_BOTTOM,
    NUB_FRONT,
    NUB_TOP,
    SLIDE_FRONT,
    TUBE,
    TUBE_Y,
    TUBE_Z,
    clamp_slide,
)

RING_WALL = 2
BACK = 1  # thickness of the plate between the ring and the slide
NOTCH_ROOM = 0.2  # around the nub of the finger


@component(name="Tube clamp", color="#d8d8d8")
class TubeClamp:
    """A ring that is open at the front, with the rail of the slide behind it.

    It is drawn where it sits in a coupler, with the middle of its slide on X = 0.
    """

    grip = Parameter(0.4)  # how much smaller the ring is than the tube

    def build(self):
        ring = self._ring()
        # The edges of the coupler come behind the ring, so there it stops.
        ring = ring.split(Plane.XZ.offset(-SLIDE_FRONT)).negative
        # The slide is behind the ring, with the wide side of its rail to the coupler.
        slide = clamp_slide(CLAMP_TOP - CLAMP_BOTTOM, BACK).rotate(x=90, y=90)
        slide = slide.at(y=SLIDE_FRONT, z=midpoint(CLAMP_BOTTOM, CLAMP_TOP))
        return ring + slide - self._notch()

    # --- The parts -------------------------------------------------------------------

    def _ring(self):
        r"""Three quarters of a ring around the tube, with round ends.

        Seen from the right, with the coupler on the left:

            Z
            |     .--2.
            |   /   ,--.1        1: the outside of the ring
            |  |   (    3        2, 3: the round end
            |   \   `--.
            |     '--'           the lower half is the mirror image
            +------------- Y
        """
        inner = half(TUBE - self.grip)
        outer = inner + RING_WALL
        middle = midpoint(inner, outer)
        slope = sqrt(0.5)  # the opening goes 45 degrees up and down
        # The outermost point of a round end.
        along, across = slope * (middle + 1), slope * (middle - 1)
        with Sketch(Plane.YZ.offset(-half(CLAMP_WIDTH))) as side:
            (
                Outline(TUBE_Y + slope * outer, TUBE_Z + slope * outer)
                .arc_to(
                    TUBE_Y + slope * outer,
                    TUBE_Z - slope * outer,
                    through=(TUBE_Y - outer, TUBE_Z),
                )
                .arc_to(
                    TUBE_Y + slope * inner,
                    TUBE_Z - slope * inner,
                    through=(TUBE_Y + along, TUBE_Z - across),
                )
                .arc_to(
                    TUBE_Y + slope * inner,
                    TUBE_Z + slope * inner,
                    through=(TUBE_Y - inner, TUBE_Z),
                )
                .arc_to(
                    TUBE_Y + slope * outer,
                    TUBE_Z + slope * outer,
                    through=(TUBE_Y + along, TUBE_Z + across),
                )
                .close()
            )
        return side.extrude(CLAMP_WIDTH)

    def _notch(self):
        """The notch in the back of the rail, into which the nub of the finger falls."""
        front = NUB_FRONT + NOTCH_ROOM
        depth = 2  # it begins behind the rail
        low, high = NUB_BOTTOM - NOTCH_ROOM, NUB_TOP + NOTCH_ROOM
        return Box(
            FINGER_WIDTH + FINGER_GAP, depth, high - low, anchor=Anchor.BOTTOM
        ).at(y=front - half(depth), z=low)


model = TubeClamp()
