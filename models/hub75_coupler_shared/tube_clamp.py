r"""What a coupler needs to hold a clamp, with which it hangs on a tube of the frame.

The clamp is a loose part that slides on the coupler from above. There are two ways, and
a coupler has one of them:

    Tube rail        the coupler has a rail, and the clamp a groove
    Tube receiver    the coupler has a groove, and the clamp a rail

Both seen from above, with the panel at the top. The clamp comes toward you:

        Y       tube rail                      tube receiver
        |
        |     #   _______   #               #             #   the wall
        |     #   \_   _/   #               ###         ###   EDGE_FRONT
        |     #     | |     #               ##/         \##
        |     #_____|_|_____#   FLOOR       #_  _______  _#   RECEIVER_FLOOR
        |     ###############               ##  finger   ##
        |     ###############               ##  #######  ##   the back
        +---------------------------- X

The tube receiver has a click: a finger in the back, with a nub that falls into the
clamp. The tube rail has none yet.

Both slides are a `Dovetail` of CBF: `RAIL_DOVETAIL` and `RECEIVER_DOVETAIL`. It makes
the rail and the groove from the same sizes, so that the two always fit.

The tube lies along X, in front of the outside of the panels. These sizes belong to the
clamps and the tube. They are the same for every size of the couplers.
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
ROOM_BOTTOM = 1.8
ROOM_TOP = 20  # past the end of every coupler
ROOM_DEPTH = 15  # past the guides of every size

# --- Tube rail ------------------------------------------------------------------------

FLOOR = -0.55
RAIL_BOTTOM, RAIL_TOP = 2, 16.75
# The sides are steeper than 45 degrees: 1 up, 0.85 aside.
RAIL_DOVETAIL = Dovetail(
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
    rail = RAIL_DOVETAIL.rail(RAIL_TOP - RAIL_BOTTOM, lead=RAIL_LEAD)
    return _upright(rail).at(y=FLOOR, z=midpoint(RAIL_BOTTOM, RAIL_TOP))


# --- Tube receiver --------------------------------------------------------------------

CLEARANCE = 0.2  # the room that the clamp needs to slide, at every wall
RECEIVER_FLOOR = -1
EDGE_FRONT = 2.3  # of the edges that hold the clamp
SLIDE_FRONT = EDGE_FRONT + CLEARANCE  # here the rail stands on the clamp


def receiver_dovetail(clearance):
    """The slide of the clamp and the receiver. Only the groove has the clearance.

    The rail is as wide as the ring of the clamp, and not wider, because the clamp is
    printed on its side. So the edges that hold it are behind the ring.

    Every corner is round, because a sharp inner corner is where a part breaks. The
    `Dovetail` gives the groove a larger radius where that is needed for the clearance.
    """
    return Dovetail(
        width=CLAMP_WIDTH,
        height=SLIDE_FRONT - RECEIVER_FLOOR - CLEARANCE,
        clearance=clearance,
        lip=0.8,
        neck=1.3,
        radius=0.3,
    )


RECEIVER_DOVETAIL = receiver_dovetail(CLEARANCE)

# The finger stands in the back of the coupler, and only its foot is fixed.
FINGER_WIDTH = 6
FINGER_GAP = 0.8  # the slits beside it
NUB_BOTTOM, NUB_TOP = 14, 16.8
NUB_FRONT = -0.2  # it goes 0.6 into the clamp, which begins at -0.8


def clamp_slide(length, back):
    r"""The rail of a clamp, on a plate of `back` thick. It lies along X, rail up.

    Seen from the end. The edges of the receiver (e) go between the rail and the plate:

        Z
        |     .---------.
        |     '-.     .-'      the rail, with its wide side up
        |    eee \   / eee
        |    eee|     |eee
        |    .--'     '--.     Z = 0: the plate, as wide as the rail
        |    '-----------'
        +-------------------- Y

    Printed on its side, the rail and the plate both lie on the bed. Between them it
    only has to bridge the slot for an edge.
    """
    plate = Box(length, CLAMP_WIDTH, back, anchor=Anchor.TOP)
    return plate + RECEIVER_DOVETAIL.rail(length)


def receiver_groove():
    """What to cut out of the coupler for the slide. It is open at the top."""
    groove = RECEIVER_DOVETAIL.groove(ROOM_TOP - ROOM_BOTTOM)
    return _upright(groove).at(y=SLIDE_FRONT, z=midpoint(ROOM_BOTTOM, ROOM_TOP))


def finger_thickness(base):
    """The finger is thinner in a thin base, so that the clamp never rubs over it."""
    return cadmath.min(1.2, base - 1.2)


def finger_room(base):
    """What to cut away in front of the finger, so that the clamp slides past it."""
    front = finger_thickness(base) - base
    return Box(
        FINGER_WIDTH + 2 * FINGER_GAP,
        EDGE_FRONT - front,
        ROOM_TOP - ROOM_BOTTOM,
        anchor=Anchor.FRONT_BOTTOM,
    ).at(y=front, z=ROOM_BOTTOM)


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
    inside = finger_thickness(base) - base - 0.5  # a little in the finger
    front = finger_thickness(base) - base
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


def clamp_room(floor):
    """What to cut away for a clamp, in the middle on X, also from the guide."""
    return Box(
        CLAMP_ROOM,
        ROOM_DEPTH,
        ROOM_TOP - ROOM_BOTTOM,
        anchor=Anchor.FRONT_BOTTOM,
    ).at(y=floor, z=ROOM_BOTTOM)


def tube_room(length):
    r"""What to cut away around the tube, to both sides of the middle.

    High guides come past the middle of the tube. There the room goes straight on, so
    that the tube can come in from the front:

        Z
        |    .-------
        |   (    O        O: the middle of the tube
        |    '-------
        +------------- Y
    """
    tube = Cylinder(d=TUBE_ROOM, h=length, axis=Axis.X, anchor=Anchor.CENTER)
    front = Box(length, TUBE_ROOM, TUBE_ROOM, anchor=Anchor.FRONT)
    return (tube + front).at(y=TUBE_Y, z=TUBE_Z)


def _upright(slide):
    """Turn a rail or groove that lies along X: its right end up, its top to +Y."""
    return slide.rotate(x=-90, y=-90)
