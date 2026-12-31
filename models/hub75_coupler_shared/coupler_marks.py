"""The marks on the back of a coupler: a ruler, and holes to measure from.

Both lie along the arms of the coupler. Each function is for one arm, and
the coupler repeats what it gives for its other arms.
"""

from cbf import Axis, Linear, Outline, Plane, Rectangle, Sketch, cadmath
from cbf.helpers import half

PITCH = 10  # from one long line to the next, and from hole to hole
END_MARGIN = 4  # stay this far from the end of an arm
LINE_WIDTH = 0.8
SHORT_LINE, LONG_LINE = 2.2, 4
FIRST_HOLE = 2 * PITCH  # the screws and the pins are before it
HOLE_DIAMETER = 3
BOTTOM_DIAMETER = 2  # of a measuring hole, where it is tapered


def middle_cross():
    """Draw the cross in the middle, which is 0 of the ruler."""
    Rectangle(6, LINE_WIDTH)
    Rectangle(LINE_WIDTH, 6)


def lines_to_the_right(line, first, length):
    """Draw a row of lines on the arm to the right, one for every 10 mm.

    `line` is how long each line is: SHORT_LINE or LONG_LINE. The first one is at
    `first`, and `length` goes from the middle to the end of the arm.
    """
    start = Rectangle(LINE_WIDTH, line).at(x=first)
    return start.pattern(Linear(_lines_along(first, length), x=PITCH))


def lines_to_the_left(line, first, length):
    """Draw a row of lines on the arm to the left, just as `lines_to_the_right`."""
    start = Rectangle(LINE_WIDTH, line).at(x=-first)
    return start.pattern(Linear(_lines_along(first, length), x=-PITCH))


def lines_up(line, first, length):
    """Draw a row of lines on the arm up, just as `lines_to_the_right`."""
    start = Rectangle(line, LINE_WIDTH).at(y=first)
    return start.pattern(Linear(_lines_along(first, length), y=PITCH))


def lines_down(line, first, length):
    """Draw a row of lines on the arm down, just as `lines_to_the_right`."""
    start = Rectangle(line, LINE_WIDTH).at(y=-first)
    return start.pattern(Linear(_lines_along(first, length), y=-PITCH))


def _lines_along(first, length):
    """How many lines fit, when the first one is at `first`."""
    room = length - END_MARGIN - half(LINE_WIDTH) - first
    return cadmath.floor(room / PITCH) + 1


def line_depth(base):
    """How deep the lines are: less in a thin base."""
    return cadmath.min(0.4, base - 0.2)


def holes_along(length):
    """How many measuring holes fit in one row on an arm, from FIRST_HOLE."""
    room = length - END_MARGIN - half(HOLE_DIAMETER) - FIRST_HOLE
    return cadmath.floor(room / PITCH) + 1


def measuring_hole(base):
    r"""One blind hole with a tapered bottom, with its axis on Y.

    `base` is the thickness of the base.

    The right half of a hole, with the back at the bottom:

        Y
        |
        5--4           the bottom, 2 wide
        |   \
        |    3         0.5 mm lower it is 3 wide
        |    |
        1----2         the back
    """
    # A thin base gets less deep holes, so that a floor of at least 0.7 is left.
    depth = cadmath.min(2, base - 0.7)
    taper = cadmath.min(0.5, half(depth))
    with Sketch(Plane.XY) as section:
        (
            Outline(0, -base)  # 1
            .right(half(HOLE_DIAMETER))  # 2
            .up(depth - taper)  # 3
            .line_to(half(BOTTOM_DIAMETER), depth - base)  # 4
            .line_to(0, depth - base)  # 5
            .close()
        )
    return section.revolve(Axis.Y)


def middle_of(half_width):
    """Where a row lies: halfway the middle and the side of an arm, on 2.5 mm."""
    return cadmath.round(half(half_width) / 2.5) * 2.5
