r"""What a coupler needs to hold a clamp, with which it hangs on a tube of the frame.

The clamp is a loose part that slides on the coupler from above. There are two ways, and
a coupler has one of them:

    Tube rail        the coupler has a rail, and the clamp a groove
    Tube receiver    the coupler has a groove, and the clamp a rail

Both seen from above, with the panel at the top. The clamp comes toward you:

        Y       tube rail                      tube receiver
        |
        |     #   _______   #               #               #   WALL_FRONT
        |     #   \_   _/   #               #__           __#   FOOT_FRONT
        |     #     | |     #               ###\         /###
        |     #_____|_|_____#               ##/___________\##   FLOOR
        |     ###############               #################
        |     ###############               #################   the back
        +---------------------------- X

The tube lies along X, in front of the outside of the panels. These sizes belong to the
clamps and the tube. They are for couplers in the size Medium.
"""

from cbf import Anchor, Axis, Box, Cylinder, Dovetail, cadmath
from cbf.helpers import half, midpoint

TUBE_Y, TUBE_Z = 8.5, 10
TUBE_ROOM = 10.5  # diameter, for a tube of 10

# The clamp slides between two walls. They come as far as the tube allows.
CLAMP_ROOM = 12.5  # wide, for a clamp of 12
FLOOR = -0.55
WALL_FRONT = TUBE_Y - half(TUBE_ROOM)
ROOM_BOTTOM = 1.8
ROOM_TOP = 20  # past the end of every coupler

SLIDE_TOP = 16.75  # of the rail, and of the foot with the groove

# The rail on the coupler. The sides are steeper than 45 degrees: 1 up, 0.85 aside.
RAIL_BOTTOM = 2
RAIL = Dovetail(
    width=6.6,
    height=1.7,
    clearance=0.2,
    angle=cadmath.atan(1 / 0.85),
    lip=0.4,
    neck=0.3,
)
RAIL_LEAD = 0.18  # the top is this much smaller, so that it finds the groove

# The groove in the coupler, in a foot between the two walls.
FOOT_FRONT = 1.45
RECEIVER = Dovetail(width=12, height=1.8, clearance=0.2, lip=0.8, neck=0.4)


def clamp_room(guide):
    """What to cut away for a clamp, in the middle on X, also from the guide."""
    front = guide + 1
    return Box(
        CLAMP_ROOM, front - FLOOR, ROOM_TOP - ROOM_BOTTOM, anchor=Anchor.BOTTOM
    ).at(y=midpoint(FLOOR, front), z=ROOM_BOTTOM)


def tube_rail():
    """The rail that stands on the floor of the room, in the middle on X."""
    rail = RAIL.rail(SLIDE_TOP - RAIL_BOTTOM, lead=RAIL_LEAD)
    return _upright(rail).at(y=FLOOR, z=midpoint(RAIL_BOTTOM, SLIDE_TOP))


def receiver_foot():
    """The block that fills the room again, for the groove. See `receiver_groove`."""
    return Box(
        CLAMP_ROOM, FOOT_FRONT - FLOOR, SLIDE_TOP - ROOM_BOTTOM, anchor=Anchor.BOTTOM
    ).at(y=midpoint(FLOOR, FOOT_FRONT), z=ROOM_BOTTOM)


def receiver_groove():
    """What to cut out of the foot. It is open at the top, and as deep as the room."""
    groove = RECEIVER.groove(ROOM_TOP - ROOM_BOTTOM)
    return _upright(groove).at(y=FOOT_FRONT, z=midpoint(ROOM_BOTTOM, ROOM_TOP))


def tube_room(length):
    """What to cut away around the tube, to both sides of the middle."""
    tube = Cylinder(d=TUBE_ROOM, h=length, axis=Axis.X, anchor=Anchor.CENTER)
    return tube.at(y=TUBE_Y, z=TUBE_Z)


def _upright(slide):
    """Turn a rail or groove that lies along X: its right end up, its top to +Y."""
    return slide.rotate(x=-90, y=-90)
