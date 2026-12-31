"""The loose clamp that holds a HUB75 coupler on a tube of 10 mm.

It snaps around the tube, and slides from above into a coupler of the kind Tube receiver
until it clicks. To take it off, bend the finger in the back of the coupler away
with a small screwdriver, in the opening above it. The slide and the click are in
`tube_clamp.py`, with those of the coupler. The slide is a `Dovetail` of CBF, which also
makes the groove in the coupler.

Print it on its side, without support. The ring and the slide are equally wide, so both
lie flat on the bed. Then the layers go around the ring, and it does not split when it
bends open.

Why it is made this way, and the calculations, are in `design.md`.

---
title: HUB75 tube clamp for the tube receiver
source: "`hub75_tube_clamp`, variant Male, in the CBPF catalog, with a stronger slide"
expected:
  solids: 1
  volume: 1011.5823
  minimum: [-6, -0.8, 2]
  maximum: [6, 11.47434, 18]
  reason: >-
    Calculated in `calculation.py`, without a CAD program. See `design.md`.
"""

from cbf import (
    Anchor,
    Box,
    Edges,
    Outline,
    Parameter,
    Plane,
    Sketch,
    cadmath,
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
    ClampSlide,
)

NOTCH_ROOM = 0.2  # around the nub of the finger


@component(name="Tube clamp", color="#d8d8d8")
class TubeClamp:
    """A ring that is open at the front, with the rail of the slide behind it.

    It is drawn where it sits in a coupler, with the middle of its slide on X = 0.

    `grip` and `mouth` decide how it feels. With more grip it holds the tube tighter.
    With a wider mouth it snaps on more easily, and comes off more easily too. How far
    the plastic stretches then is in `design.md`.
    """

    grip = Parameter(0.4)  # how much narrower than the tube the ring is printed
    mouth = Parameter(8.5)  # the opening through which the tube goes in, as printed
    wall = Parameter(1.2)  # thickness of the ring
    chamfer = Parameter(0.3)  # around the ring and the plate, for the bed and the tube
    root = Parameter(0.5)  # the round corner between an arm and the plate
    on_tube = False  # drawn as it sits around the tube, for an assembly

    def build(self):
        # The slide is behind the ring, with the wide side of its rail to the coupler.
        slide = ClampSlide().rotate(x=90, y=90)
        slide = slide.at(y=SLIDE_FRONT, z=midpoint(CLAMP_BOTTOM, CLAMP_TOP))
        # The edges of the coupler come behind the ring, so it stops in the plate.
        middle_of_plate = SLIDE_FRONT + half(slide.back)
        ring = self._ring().split(Plane.XZ.offset(-middle_of_plate)).negative
        body = ring + slide - self._notch()
        # Round where the arms stand on the plate, because there they bend the most.
        body = body.fillet(self.root, Edges.between(slide.plate_face, ring.side))
        # Around both ends of the ring, on along the plate, and over its top and bottom.
        # One end of the ring lies on the bed. A chamfer needs no support there, and a
        # fillet does.
        return body.chamfer(
            self.chamfer,
            Edges.between(ring.top, ring.side),
            Edges.between(ring.bottom, ring.side),
            *slide.plate_ends,
            tangent_chain=True,
        )

    # --- The parts -------------------------------------------------------------------

    def _ring(self):
        r"""A ring around the tube that is open at the front, with round ends.

        Seen from the right, with the coupler on the left:

            Z
            |     .--2.
            |   /   ,--.1        1: the outside of the ring
            |  |   (    3        2, 3: the round end
            |   \   `--.             between the two ends is the mouth
            |     '--'           the lower half is the mirror image
            +------------- Y
        """
        inner = half(TUBE - self.grip)
        middle = inner + half(self.wall)  # to the middle of the wall
        # The middle of a round end, seen from the middle of the tube.
        end_z = half(self.mouth + self.wall)
        end_y = cadmath.sqrt(middle**2 - end_z**2)
        # The direction to it, 1 long.
        to_y, to_z = end_y / middle, end_z / middle
        if self.on_tube:
            # The ring bends open, and does not get longer. So on a wider circle an end
            # is at a smaller angle from the back.
            angle = 2 * cadmath.atan((middle + end_y) / end_z)
            inner = half(TUBE)
            angle = angle * middle / (inner + half(self.wall))
            middle = inner + half(self.wall)
            to_y, to_z = -cadmath.cos(angle), cadmath.sin(angle)
        outer = inner + self.wall
        # The outermost point of a round end.
        tip_y = middle * to_y + half(self.wall) * to_z
        tip_z = middle * to_z - half(self.wall) * to_y

        with Sketch(Plane.YZ.offset(-half(CLAMP_WIDTH))) as side:
            (
                Outline(TUBE_Y + to_y * outer, TUBE_Z + to_z * outer)
                .arc_to(
                    TUBE_Y + to_y * outer,
                    TUBE_Z - to_z * outer,
                    through=(TUBE_Y - outer, TUBE_Z),
                )
                .arc_to(
                    TUBE_Y + to_y * inner,
                    TUBE_Z - to_z * inner,
                    through=(TUBE_Y + tip_y, TUBE_Z - tip_z),
                )
                .arc_to(
                    TUBE_Y + to_y * inner,
                    TUBE_Z + to_z * inner,
                    through=(TUBE_Y - inner, TUBE_Z),
                )
                .arc_to(
                    TUBE_Y + to_y * outer,
                    TUBE_Z + to_z * outer,
                    through=(TUBE_Y + tip_y, TUBE_Z + tip_z),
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
