"""The sizes of the back of a HUB75 panel, where the couplers fit.

They belong to the panel, so they are the same for every coupler and every size of it.
"""

# Each panel has a rib along its edges, and beside it a bay with round corners. The
# guides of the coupler stand in the bays, against the ribs. The corner of one panel:
#
#     Z
#     |       |
#     |  rib  |     bay
#     |       |
#     |        `.             the corner of the bay: BAY_RADIUS
#     |          `--------
#     |             rib       RIB_Z high
#     +------------------- X
#       RIB_X
#       wide
#
RIB_X = 12.6265625
RIB_Z = 9.9909375
BAY_RADIUS = 4.990625

# Close to the middle are two screws, and two bushings with a hole for a pin.
SCREW_X = 8
PIN_X = 8
PIN_Z = 11
BUSHING_DIAMETER = 14
SCREW_TUBE_DIAMETER = 8.5  # a tube around the screw sticks out of the panel
SCREW_TUBE_HEIGHT = 0.9
ROOM = 0.45  # free space around the bushings and the tubes

SEAM = 2.8  # the space between two panels

# At the edge of the display, Z = 0 is the outside of the panels, and they are at -Z.
# The rib along the edge lies a little inside, and the screws and bushings below it:
#
#     Z
#     |
#     +------------------- X   outside of the panel
#     |-------------------     EDGE_RIB_TOP
#     |   O       rib          EDGE_SCREW_Z
#     |        .----------     EDGE_RIB_BOTTOM
#     |  rib  |
#     |       |     bay        the bushing is PIN_Z below the screw
#
EDGE_RIB_TOP = -1.395
EDGE_RIB_BOTTOM = -10.8852578125
EDGE_SCREW_Z = -8

# Only the left panel has one more thing: a pin on its back, close to the seam. It is so
# far down that only the longest couplers reach it.
PANEL_PIN_X = -5
PANEL_PIN_Z = -50
PANEL_PIN_ROOM = 3.7  # diameter of the hole that the pin needs
PANEL_PIN_PAST = 55  # from the outside of the panel to well past the pin
