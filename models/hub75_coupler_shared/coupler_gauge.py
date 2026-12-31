r"""What makes a gauge of a coupler: a small print that shows whether it fits a panel.

A gauge is the coupler itself, with the sizes of `GAUGE`: short arms, a thin base, and
thin and low guides. So its holes, pins and round corners are those of the coupler. The
arms are cut off where the guides go on straight, because there is nothing more to see.

Then the base gets a cross of slots around every screw and bushing. Through it you see
what lies behind, and how far it is off. Seen from the back:

        |               \     /
     ---O---  a screw     \ /      a bushing. The pin stays in the middle, and at
        |                 / \      the ends you see the edge of the bushing.
                        /     \
"""

from cbf import Anchor, Box
from cbf.helpers import midpoint
from hub75_panel import BUSHING_DIAMETER, ROOM

GAUGE = {
    "size": 60,
    "wall": 1.2,
    "base": 1.6,
    "guide": 3,
    "marks": False,
}
SLOT = 1.5
SCREW_SLOTS = 8  # how long the slots are, from end to end
BUSHING_SLOTS = BUSHING_DIAMETER + 2 * ROOM  # up to the wall around it
ARM_X, ARM_Z = 22, 20  # where the arms end: 4 past the round corners of the guides


def what_stays(left, right, bottom, top):
    """Return a block as large as the part of the coupler that the gauge keeps."""
    past = 20  # more than the thickness, to both sides
    block = Box(right - left, past, top - bottom, anchor=Anchor.BOTTOM)
    return block.at(x=midpoint(left, right), z=bottom)


def screw_slots():
    """Return the cross for a screw. It cuts only the base, up to Y = 0."""
    return _cross(SCREW_SLOTS)


def bushing_slots():
    """Return the cross for a bushing, turned so that it stays clear of the screw."""
    return _cross(BUSHING_SLOTS).rotate(y=45)


def _cross(length):
    depth = GAUGE["base"] + 1
    lying = Box(length, depth, SLOT, anchor=Anchor.BACK)
    return lying + Box(SLOT, depth, length, anchor=Anchor.BACK)
