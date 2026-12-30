"""The marks on the back of a coupler: a ruler, and holes to measure from.

Both lie along the arms of the coupler. An arm goes RIGHT, LEFT, UP or DOWN from the
middle, and has a length from the middle to its end.
"""

from cbf import Circle, Linear, Plane, Rectangle, Sketch, cadmath
from cbf.helpers import half

# How an arm goes over the drawing: along x and along y.
RIGHT, LEFT = (1, 0), (-1, 0)
UP, DOWN = (0, 1), (0, -1)

PITCH = 10  # from one long line to the next, and from hole to hole
END_MARGIN = 4  # stay this far from the end of an arm
LINE_WIDTH = 0.8
HOLE_DIAMETER = 3


def ruler(base, arms):
    """What to cut away for the lines: a cross in the middle, and a line for every 5 mm.

    `base` is the thickness of the base. Each arm is `(direction, length, first)`, where
    `first` is the number of its first line: 1 is at 5 mm, 2 at 10 mm.

    An arm to the right, with first=3 to stay clear of a screw:

          |
        --+--   O    .    |    .    |    .
          |          |    |    |    |    |
                     '    |    '    |    '
          0     8    15   20   25   30   35       X in mm
              screw  3    4    5    6    7        number of the line

    At every 10 mm the line is long, and halfway it is short.
    """
    with Sketch(Plane.XZ.offset(base)) as drawing:
        Rectangle(6, LINE_WIDTH)
        Rectangle(LINE_WIDTH, 6)
        for direction, length, first in arms:
            # The long lines and the short ones are a row each.
            _row_of_lines(direction, length, first)
            _row_of_lines(direction, length, first + 1)
    return drawing.extrude(-cadmath.min(0.4, base - 0.2))


def _row_of_lines(direction, length, first):
    """Draw line `first` of an arm, and every second line after it."""
    x, y = direction
    step = PITCH / 2
    last = cadmath.floor((length - END_MARGIN - half(LINE_WIDTH)) / step)
    count = cadmath.floor(half(last - first)) + 1

    line = 4 if first % 2 == 0 else 2.2
    size = (LINE_WIDTH, line) if x else (line, LINE_WIDTH)  # across the arm
    shape = Rectangle(*size).at(x * first * step, y * first * step)
    shape.pattern(Linear(count, x=x * PITCH, y=y * PITCH))


def measuring_holes(base, rows):
    """What to cut away for blind holes at every 10 mm.

    `base` is the thickness of the base. Each row is `(direction, length, beside)`: the
    arm, and how far the row lies beside its middle, to the right or up.

    Cut through one hole, with the back at the bottom:

             .--.
           .-'  '-.       2 wide, up to 2 mm deep
           |      |       3 wide, up to 0.5 mm less deep
        ---'      '---    the back
    """
    # A thin base gets less deep holes, so that a floor of at least 0.7 is left.
    depth = cadmath.min(2, base - 0.7)
    step = cadmath.min(0.5, half(depth))
    wide = _holes(base, rows, HOLE_DIAMETER, depth - step)
    return wide + _holes(base, rows, 2, depth)


def _holes(base, rows, diameter, depth):
    """All holes of the rows, with one diameter and one depth."""
    with Sketch(Plane.XZ.offset(base)) as drawing:
        for (x, y), length, beside in rows:
            # The first hole is at 20 mm, because the screws and the pins are before it.
            room = length - END_MARGIN - half(HOLE_DIAMETER)
            count = cadmath.floor(room / PITCH) - 1
            first = (2 * PITCH * x, beside) if x else (beside, 2 * PITCH * y)
            hole = Circle(d=diameter).at(*first)
            hole.pattern(Linear(count, x=x * PITCH, y=y * PITCH))
    return drawing.extrude(-depth)


def middle_of(half_width):
    """Where a row lies: halfway the middle and the side of an arm, on 2.5 mm."""
    return cadmath.round(half(half_width) / 2.5) * 2.5
