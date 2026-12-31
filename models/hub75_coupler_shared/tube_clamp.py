r"""What a coupler needs to hold a clamp, with which it hangs on a tube of the frame.

The clamp is a loose part that slides on the coupler from above. There are two ways, and
a coupler has one of them:

    Tube rail        the coupler has a rail, and the clamp a groove
    Tube receiver    the coupler has a groove, and the clamp a rail

Both seen from above, with the panel at the top. The clamp comes toward you:

        Y       tube rail                      tube receiver
        |
        |     #   _______   #               ##           ##   WALL_FRONT
        |     #   \_   _/   #               ##           ##
        |     #     | |     #               #/           \#
        |     #_____|_|_____#   FLOOR       |__  _____  __|   RECEIVER_FLOOR
        |     ###############               ###  finger ###
        |     ###############               ###  #####  ###   the back
        +---------------------------- X

The tube receiver has a click: a finger in the back, with a nub that falls into the
clamp. The tube rail has none yet.

The tube lies along X, in front of the outside of the panels. These sizes belong to the
clamps and the tube. They are for couplers in the size Medium.
"""

from cbf import (
    Anchor,
    Axis,
    Box,
    Cylinder,
    Dovetail,
    Linear,
    Outline,
    Plane,
    Sketch,
    cadmath,
)
from cbf.helpers import half, midpoint

TUBE_Y, TUBE_Z = 8.5, 10
TUBE = 10  # diameter
TUBE_ROOM = 10.5  # what the coupler leaves free for it

# The clamp slides between two walls. They come as far as the tube allows.
CLAMP_WIDTH, CLAMP_ROOM = 12, 12.5
CLAMP_BOTTOM, CLAMP_TOP = 2, 18
WALL_FRONT = TUBE_Y - half(TUBE_ROOM)
ROOM_BOTTOM = 1.8
ROOM_TOP = 20  # past the end of every coupler

# --- Tube rail ------------------------------------------------------------------------

FLOOR = -0.55
RAIL_BOTTOM, RAIL_TOP = 2, 16.75
# The sides are steeper than 45 degrees: 1 up, 0.85 aside.
RAIL = Dovetail(
    width=6.6,
    height=1.7,
    clearance=0.2,
    angle=cadmath.atan(1 / 0.85),
    lip=0.4,
    neck=0.3,
)
RAIL_LEAD = 0.18  # the top is this much smaller, so that it finds the groove


def tube_rail():
    """The rail that stands on the floor of the room, in the middle on X."""
    rail = RAIL.rail(RAIL_TOP - RAIL_BOTTOM, lead=RAIL_LEAD)
    return _upright(rail).at(y=FLOOR, z=midpoint(RAIL_BOTTOM, RAIL_TOP))


# --- Tube receiver --------------------------------------------------------------------

CLEARANCE = 0.2  # the room that the clamp needs to slide, at every wall
RECEIVER_FLOOR = -1


def receiver_slide(clearance):
    """The slide of the clamp and the receiver. Only the groove has the clearance.

    The rail of the clamp hangs from WALL_FRONT, and the groove goes down to
    RECEIVER_FLOOR. So the edges that hold the clamp are as thick as the walls allow.
    """
    return Dovetail(
        width=15,
        height=WALL_FRONT - RECEIVER_FLOOR - CLEARANCE,
        clearance=clearance,
        lip=1,
        neck=1.55,
    )


RECEIVER = receiver_slide(CLEARANCE)

# The finger stands in the back of the coupler, and only its foot is fixed.
FINGER_WIDTH, FINGER_THICKNESS = 6, 1.2
FINGER_GAP = 0.8  # the slits beside it
NUB_BOTTOM, NUB_TOP = 14, 16.8
NUB_FRONT = -0.2  # it goes 0.6 into the clamp, which begins at -0.8


def receiver_groove():
    """What to cut out of the coupler for the slide. It is open at the top."""
    groove = RECEIVER.groove(ROOM_TOP - ROOM_BOTTOM)
    return _upright(groove).at(y=WALL_FRONT, z=midpoint(ROOM_BOTTOM, ROOM_TOP))


def finger_room(base):
    """What to cut away in front of the finger, so that the clamp slides past it."""
    front = FINGER_THICKNESS - base
    return Box(
        FINGER_WIDTH + 2 * FINGER_GAP,
        WALL_FRONT - front,
        ROOM_TOP - ROOM_BOTTOM,
        anchor=Anchor.BOTTOM,
    ).at(y=midpoint(front, WALL_FRONT), z=ROOM_BOTTOM)


def finger_slits(base):
    """The two slits that make the finger loose from the back."""
    aside = half(FINGER_WIDTH + FINGER_GAP)
    slit = Box(FINGER_GAP, 2 * base, ROOM_TOP - ROOM_BOTTOM, anchor=Anchor.BOTTOM)
    return slit.at(x=-aside, y=-base, z=ROOM_BOTTOM).pattern(Linear(2, x=2 * aside))


def finger_nub(base):
    r"""The nub on the finger. The clamp pushes it back, and then it falls in the notch.

    Seen from the right:

        Z
        |  4         NUB_TOP
        |  |\
        |  | \       here the clamp comes down along the slope
        |  |  3
        |  1--2      NUB_BOTTOM: square, so the clamp cannot go up again
        +------- Y
    """
    inside = FINGER_THICKNESS - base - 0.5  # a little in the finger
    front = FINGER_THICKNESS - base
    with Sketch(Plane.YZ.offset(-half(FINGER_WIDTH))) as side:
        (
            Outline(inside, NUB_BOTTOM)  # 1
            .line_to(NUB_FRONT, NUB_BOTTOM)  # 2
            .line_to(NUB_FRONT, NUB_BOTTOM + 0.6)  # 3
            .line_to(front, NUB_TOP)  # 4
            .line_to(inside, NUB_TOP)
            .close()
        )
    return side.extrude(FINGER_WIDTH)


# --- Both -----------------------------------------------------------------------------


def clamp_room(guide, floor):
    """What to cut away for a clamp, in the middle on X, also from the guide."""
    front = guide + 1
    return Box(
        CLAMP_ROOM, front - floor, ROOM_TOP - ROOM_BOTTOM, anchor=Anchor.BOTTOM
    ).at(y=midpoint(floor, front), z=ROOM_BOTTOM)


def tube_room(length):
    """What to cut away around the tube, to both sides of the middle."""
    tube = Cylinder(d=TUBE_ROOM, h=length, axis=Axis.X, anchor=Anchor.CENTER)
    return tube.at(y=TUBE_Y, z=TUBE_Z)


def _upright(slide):
    """Turn a rail or groove that lies along X: its right end up, its top to +Y."""
    return slide.rotate(x=-90, y=-90)
