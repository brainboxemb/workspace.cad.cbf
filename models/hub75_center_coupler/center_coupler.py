"""The coupler in the middle of a display, where the corners of four HUB75 panels meet.

It is screwed on the back of the panels and keeps them in line.

How it lies: the panels touch the plane Y = 0, with X to the right and Z up. The base is
behind them, at -Y. What goes into the panels is at +Y.

    Seen from the back:            Seen from above:

              Z                                   Y
          .---|---.                    guide  pin | ridge
          |   |   |                       _    .  |   .    _
     .----'   |   '----.                 | |  _|_ | _|_   | |
     |        O--------|--- X        ----+-+-+---+-+---+--+-+---- X
     '----.       .----'             |                         |  base
          |       |                  '-------------------------'
          '-------'

The sizes of the panel, the screw holes and pins, and the marks on the back are in
`hub75_coupler_shared/`. The couplers at the edges and corners need them too.
"""

from cbf import (
    Axis,
    Circular,
    Edges,
    Outline,
    Parameter,
    Plane,
    Rectangle,
    Rectangular,
    Sketch,
    cadmath,
    component,
)
from cbf.helpers import half
from coupler_marks import (
    FIRST_HOLE,
    LONG_LINE,
    PITCH,
    SHORT_LINE,
    holes_along,
    line_depth,
    lines_to_the_right,
    lines_up,
    measuring_hole,
    middle_cross,
    middle_of,
)
from coupler_mounting import bushing_room, pin, ridge, screw_hole
from hub75_panel import BAY_RADIUS, PIN_X, PIN_Z, RIB_X, RIB_Z, SCREW_X

END_RADIUS = 6  # the round corners at the end of an arm
TWICE = Circular(2, axis=Axis.Y)  # here, and half a turn further


@component(name="Center coupler", color="#b80d0a")
class CenterCoupler:
    """A cross that joins four panels.

    Open this file, and you can change these sizes in the CAD program.
    """

    size = Parameter(80)  # length of each arm, from end to end
    wall = Parameter(4)  # thickness of the guides
    base = Parameter(3)  # thickness of the cross
    guide = Parameter(6)  # how far the guides go into the panels
    fit = Parameter(0.25)  # space between the coupler and the panels
    screw = Parameter(3.4)  # hole for an M3 screw
    ridge = Parameter(4)  # how far the ridge goes between the panels
    marks = True  # the ruler and the measuring holes on the back

    def build(self):
        body = self._cross_with_guides()
        # Two of the four guides would touch a bushing.
        room = bushing_room(self.guide + 1).at(x=-PIN_X, z=PIN_Z)
        screw = screw_hole(self.base, self.screw).at(x=SCREW_X)
        body = body - room.pattern(TWICE) - screw.pattern(TWICE)
        body = body + pin().at(x=-PIN_X, z=PIN_Z).pattern(TWICE)
        body = body + ridge(self.size, self.ridge, self.fit)
        if self.marks:
            body = body - self._ruler()
            # Half a turn further are the arm to the left and the arm down.
            right, up = self._measuring_holes()
            body = body - right.pattern(TWICE) - up.pattern(TWICE)
        return body

    # --- Sizes that follow from the others -------------------------------------------

    @property
    def _half(self):
        """From the middle to the end of an arm."""
        return half(self.size)

    @property
    def _arm_x(self):
        """Half the width of the upright arm: up to the outside of its guides."""
        return RIB_X + self.fit + self.wall

    @property
    def _arm_z(self):
        """Half the width of the lying arm."""
        return RIB_Z + self.fit + self.wall

    @property
    def _inner_radius(self):
        """The round corner between two arms: 10, or less when the arms are short."""
        straight = self._half - cadmath.max(self._arm_x, self._arm_z)
        return cadmath.min(10, straight - END_RADIUS - 0.25)

    # --- The parts -------------------------------------------------------------------

    def _cross_with_guides(self):
        """The base with the guides on it.

        Two bars make a cross as thick as the base and the guides together. Then the
        ribs of the panels are cut out, and there only the base is left.

                   Z
              .----|----.         corner of a bar:       END_RADIUS
              |    |    |         between the two bars:  _inner_radius
              | upright |
              |    |    |
         .----'    |    '----.
         |  lying  O---------|--- X
         '----.         .----'
              |         |
              |         |
              '---------'
        """
        upright = self._bar(2 * self._arm_x, self.size)
        lying = self._bar(self.size, 2 * self._arm_z)
        cross = upright + lying
        cross = cross.fillet(
            self._inner_radius, Edges.between(upright.side, lying.side)
        )

        ribs = self._ribs()
        body = cross - ribs
        # Round the sharp ends of the guides, where a rib leaves the round end of a bar.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        body = body.fillet(tip, Edges.between(upright.side, ribs.side))
        return body.fillet(tip, Edges.between(lying.side, ribs.side))

    def _bar(self, length, height):
        """One arm of the cross, with round corners.

        The corners are rounded on the solid and not in the drawing. In a drawing,
        SolidCraft loses them when you go from Small to Medium.
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            Rectangle(length, height)
        bar = drawing.extrude(-self.base - self.guide)
        return bar.fillet(END_RADIUS, Edges.along())

    def _ribs(self):
        """What the ribs of the panels need. Beside it, the guides (#) are left.

        One quarter is drawn, and mirrored to the other three.

            Z
            |
            2------3        1 mm past the end of the arm, so that it is open there
            |      |#.
            |      |##
            |      |##      4: the round corner of the bay
            |      |###.
            |       `4#######.
            |          `------5
            |                 |
            1-----------------6--- X
        """
        past = self._half + 1
        rib_x, rib_z = RIB_X + self.fit, RIB_Z + self.fit
        with Sketch(Plane.XZ) as drawing:
            _in_four_quarters(
                Outline(0, 0)  # 1
                .line_to(0, past)  # 2
                .line_to(rib_x, past)  # 3
                .line_to(rib_x, rib_z, radius=BAY_RADIUS - self.fit)  # 4
                .line_to(past, rib_z)  # 5
                .line_to(past, 0)  # 6
                .close()
            )
        return drawing.extrude(-self.guide - 1)

    def _ruler(self):
        """The lines on the back, all in one drawing.

        At every 10 mm the line is long, and halfway it is short. So each arm has two
        rows. To the sides they begin at 15 mm, to stay clear of the screws:

              |
            --+--   O    .    |    .    |    .
              |          |    |    |    |    |
                         '    |    '    |    '
              0     8    15   20   25   30   35       X in mm
                  screw
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            middle_cross()
            lines_to_the_right(SHORT_LINE, 15, self._half).mirror(Axis.Y)
            lines_to_the_right(LONG_LINE, 20, self._half).mirror(Axis.Y)
            lines_up(SHORT_LINE, 5, self._half).mirror(Axis.X)
            lines_up(LONG_LINE, 10, self._half).mirror(Axis.X)
        return drawing.extrude(-line_depth(self.base))

    def _measuring_holes(self):
        """Two rows of holes on the arm to the right, and two on the arm up.

           Z
        o  |  o
        o  |  o
           |      o  o     hole.at(...) is the one nearest to the corner of
           +------------X  its grid, and a Rectangular makes the others
                  o  o
        """
        hole = measuring_hole(self.base)
        count = holes_along(self._half)
        beside_x, beside_z = middle_of(self._arm_x), middle_of(self._arm_z)

        right = hole.at(x=FIRST_HOLE, z=-beside_z)
        right = right.pattern(Rectangular(count, 2, x=PITCH, z=2 * beside_z))
        up = hole.at(x=-beside_x, z=FIRST_HOLE)
        up = up.pattern(Rectangular(2, count, x=2 * beside_x, z=PITCH))
        return right, up


def _in_four_quarters(shape):
    """Draw the mirror images of a shape in the first quarter of a sketch."""
    left = shape.mirror(Axis.Y)
    shape.mirror(Axis.X)
    left.mirror(Axis.X)


model = CenterCoupler()
