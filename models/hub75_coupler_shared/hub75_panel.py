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
