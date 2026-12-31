"""What every coupler has to hold a panel: screw holes, pins and a ridge.

Each function gives one solid at the origin. The panel touches the plane Y = 0, and the
base of the coupler is behind it, at -Y. The coupler puts each one in its place.
"""

from math import sqrt

from cbf import (
    Anchor,
    Axis,
    Cylinder,
    Edges,
    Outline,
    Plane,
    Rectangle,
    Sketch,
    cadmath,
)
from cbf.helpers import half
from hub75_panel import (
    BUSHING_DIAMETER,
    PANEL_PIN_ROOM,
    PANEL_PIN_X,
    PANEL_PIN_Z,
    PIN_X,
    ROOM,
    SCREW_TUBE_DIAMETER,
    SCREW_TUBE_HEIGHT,
    SEAM,
)

# Around the back of every coupler. It is printed on its back, and the first layers come
# out a little wider. A chamfer needs no support there, and a fillet does.
BACK_CHAMFER = 0.5


def screw_hole(base, screw):
    """A hole for a screw through the base, with its axis on Y.

    `base` is the thickness of the base, and `screw` the width of the hole.

    The right half of a hole, with the panel at the top:

        Y
        |
        8---------7    Y = 0, against the panel
        |         |    room for the tube around the screw
        |    5----6
        |    |         the hole for the screw
        |    |
        |    4--3
        |       |      a slightly wider edge
        1-------2      the back
    """
    edge, edge_height = 0.4, 0.2
    back = -base
    screw_radius = half(screw)
    tube_radius = half(SCREW_TUBE_DIAMETER) + ROOM
    with Sketch(Plane.XY) as section:
        (
            Outline(0, back)  # 1
            .line_to(screw_radius + edge, back)  # 2
            .line_to(screw_radius + edge, back + edge_height)  # 3
            .line_to(screw_radius, back + edge_height)  # 4
            .line_to(screw_radius, -SCREW_TUBE_HEIGHT)  # 5
            .line_to(tube_radius, -SCREW_TUBE_HEIGHT)  # 6
            .line_to(tube_radius, 0)  # 7
            .line_to(0, 0)  # 8
            .close()
        )
    return section.revolve(Axis.Y)


def with_panel_pin_room(ribs, base, x=PANEL_PIN_X):
    """Add a hole for the pin on the back of the left panel to the room for its ribs.

    Only a coupler of 100 is long enough to need it, and there the pin is just at the
    end of the arm. In a shorter coupler the hole lies past the end, and takes nothing.

    A CAD program gives a warning when a cut takes nothing. So this makes one solid of
    the hole and `ribs`, which goes on past the pin. The chamfer between them guides the
    pin into the hole, and is also why the programs do not cut them one by one.

    The right half of the hole, with the panel at the top:

        Y
        |
        6----5        1 past Y = 0, in the room for the ribs
        |    |
      --|-----`---    Y = 0, here the chamfer comes
        |    |
        |    4--3
        1-------2     the back, with a slightly wider edge as at a screw
    """
    edge, edge_height = 0.4, 0.2
    into_ribs = 1
    radius = half(PANEL_PIN_ROOM)
    with Sketch(Plane.XY) as section:
        (
            Outline(0, -base)  # 1
            .line_to(radius + edge, -base)  # 2
            .line_to(radius + edge, edge_height - base)  # 3
            .line_to(radius, edge_height - base)  # 4
            .line_to(radius, into_ribs)  # 5
            .line_to(0, into_ribs)  # 6
            .close()
        )
    hole = section.revolve(Axis.Y).at(x=x, z=PANEL_PIN_Z)
    return (ribs + hole).chamfer(edge, Edges.between(ribs.bottom, hole.side))


def pin():
    """A pin that goes into a bushing of the panel, on a wide foot, with its axis on Y.

    The right half of a pin:

        Y
        |
        6--5           the pin
        |  |
        |  4-----3
        |        |     the foot
        1--------2--- X
    """
    foot_radius, foot_height = 4.7, 2.4
    pin_radius, pin_height = 1.05, 2
    with Sketch(Plane.XY) as section:
        (
            Outline(0, 0)  # 1
            .right(foot_radius)  # 2
            .up(foot_height)  # 3
            .left(foot_radius - pin_radius)  # 4
            .up(pin_height)  # 5
            .left(pin_radius)  # 6
            .close()
        )
    return section.revolve(Axis.Y)


def bushing_room(depth):
    """What to cut away for a bushing of the panel, with its axis on Y."""
    return Cylinder(
        d=BUSHING_DIAMETER + 2 * ROOM, h=depth, axis=Axis.Y, anchor=Anchor.FRONT
    )


def bushing_wall(rib_x, z, wall, tip):
    r"""Draw what a guide needs more, for a wall of `wall` thick around a bushing.

    It is for the couplers at the edge and the corner. There the bushing is on PIN_X, at
    height `z`, and the guide begins at `rib_x`, to the right of it:

            rib_x
        Z     |    __2      higher than 1 and 2, the guide is wide enough
        |     | _-'   \
        |  O  1'       3    O: the bushing
        |     |       /
        |     5   C  /      C: the middle of a small round of `tip`, from 4 to 5
        |      \___.4

    In Small this round is the end of the guide. In the other sizes the guide goes on,
    and the round lies inside it.
    """
    radius = half(BUSHING_DIAMETER) + ROOM + wall
    # The small round touches the line at rib_x, and the large round from inside. So C
    # is `radius - tip` away from O.
    to_c = radius - tip
    right = rib_x + tip - PIN_X
    down = cadmath.sqrt(to_c * to_c - right * right)
    # From O through C to 4 is one straight line, as long as the radius.
    longer = radius / to_c
    return (
        Outline(rib_x, z)  # 1
        .line_to(PIN_X + radius * sqrt(3) / 2, z + half(radius))  # 2, 30 degrees up
        .arc_to(
            PIN_X + right * longer,
            z - down * longer,
            through=(PIN_X + radius, z),  # 3
        )  # 4
        .arc_to(rib_x, z - down, through=(rib_x + tip, z - down - tip))  # 5
        .close()
    )


def ridge(length, height, fit):
    r"""A ridge that stands in the seam between two panels, along Z.

    It gets narrower to the top, so that it finds the seam.

             Y
           __|__          top_width
          /  |  \
         /   |   \
        /    |    \
    ---+-----+-----+--- X
       |___________|      foot_width, and `sink` deep in the base
    """
    sink = 0.05  # so that the ridge and the base become one solid
    foot_width = SEAM - 2 * fit
    # Both sides come 0.1 mm in for every millimeter of height.
    top_width = foot_width - 2 * 0.1 * height

    with Sketch(Plane.XZ.offset(sink)) as foot:
        Rectangle(foot_width, length, radius=_almost_round(foot_width))
    with Sketch(Plane.XZ.offset(-height - sink)) as top:
        Rectangle(top_width, length, radius=_almost_round(top_width))
    return foot.loft(top)


def _almost_round(width):
    """The largest radius for the ends of a strip, but at most 1."""
    return cadmath.min(1, half(width) - 0.01)
