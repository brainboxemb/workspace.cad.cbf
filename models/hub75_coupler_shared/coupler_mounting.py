"""What every coupler has to hold a panel: screw holes, pins and a ridge.

Each function gives one solid at the origin. The panel touches the plane Y = 0, and the
base of the coupler is behind it, at -Y. The coupler puts each one in its place.
"""

from cbf import Anchor, Axis, Cylinder, Outline, Plane, Rectangle, Sketch, cadmath
from cbf.helpers import half
from hub75_panel import (
    BUSHING_DIAMETER,
    ROOM,
    SCREW_TUBE_DIAMETER,
    SCREW_TUBE_HEIGHT,
    SEAM,
)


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
