"""The coupler at the edge of a display, where two HUB75 panels meet.

It is screwed on the back of the panels and keeps them in line. This is the
standard one, with a ruler and measuring holes on the back. It has nothing to hold a
tube of the frame.

How it lies: the panels touch the plane Y = 0, with X to the right and Z up. Z = 0 is
the outside of the display, so the panels are at -Z. The base is behind them, at -Y.
What goes into the panels is at +Y.

    Seen from the back:                 Seen from the right:

                 Z                              Z
                 |                              |
     .-----------|-----------.             .----|--------.   guide around the
     |           O-----------|--- X        |    O--------'-- Y         edge
     |        o  |  o        |  screws     |    |________
     '-----.     |     .-----'             |    |________|   guide in the bay
           |  o  |  o  |        pins       |    |==.
           |     |     |                   |    |__|   pin
           '-----------'                   '----'
                                            base

The sizes of the panel, the screw holes and pins, and the marks on the back are in
`hub75_coupler_shared/`. The other couplers need them too.
"""

from math import sqrt

from cbf import (
    Axis,
    Edges,
    Linear,
    Outline,
    Parameter,
    Plane,
    Rectangle,
    Rectangular,
    Sketch,
    cadmath,
    component,
)
from cbf.helpers import half, midpoint
from coupler_marks import (
    FIRST_HOLE,
    LONG_LINE,
    PITCH,
    SHORT_LINE,
    holes_along,
    line_depth,
    lines_down,
    lines_to_the_right,
    measuring_hole,
    middle_cross,
    middle_of,
)
from coupler_mounting import bushing_room, pin, ridge, screw_hole
from hub75_panel import (
    BAY_RADIUS,
    BUSHING_DIAMETER,
    EDGE_RIB_BOTTOM,
    EDGE_RIB_TOP,
    EDGE_SCREW_Z,
    PIN_X,
    PIN_Z,
    RIB_X,
    ROOM,
    SCREW_X,
)

END_RADIUS = 6  # the round corners at the end of an arm
EDGE_LAND = 1  # how far the base goes on above the lying arm, in the middle
BUSHING_Z = EDGE_SCREW_Z - PIN_Z

# From the left panel to the right one.
BOTH_SCREWS = Linear(2, x=2 * SCREW_X)
BOTH_PINS = Linear(2, x=2 * PIN_X)


@component(name="Edge coupler", color="#b80d0a")
class EdgeCoupler:
    """A T that joins two panels.

    Open this file, and you can change these sizes in the CAD program.
    """

    size = Parameter(80)  # length of the lying arm, from end to end
    wall = Parameter(4)  # thickness of the guides
    base = Parameter(3)  # thickness of the T
    guide = Parameter(6)  # how far the guides go into the panels
    fit = Parameter(0.25)  # space between the coupler and the panels
    screw = Parameter(3.4)  # hole for an M3 screw
    ridge = Parameter(4)  # how far the ridge goes between the panels
    marks = True  # the ruler and the measuring holes on the back

    def build(self):
        # Sizes that follow from the others.
        reach = half(self.size)  # from the middle to the end of an arm
        # The room for the ribs of the panels.
        rib_x = RIB_X + self.fit
        rib_top = EDGE_RIB_TOP + self.fit
        rib_bottom = EDGE_RIB_BOTTOM - self.fit

        body = self._t_with_guides(reach, rib_x, rib_top, rib_bottom)
        body = body - self._lean(rib_top)

        room = bushing_room(self.guide + 1).at(x=-PIN_X, z=BUSHING_Z)
        screw = screw_hole(self.base, self.screw).at(x=-SCREW_X, z=EDGE_SCREW_Z)
        body = body - room.pattern(BOTH_PINS) - screw.pattern(BOTH_SCREWS)
        body = body + pin().at(x=-PIN_X, z=BUSHING_Z).pattern(BOTH_PINS)
        # Only down, because above Z = 0 there are no panels. It is `move` and not `at`,
        # because the ridge begins a little inside the base, and must stay there.
        body = body + ridge(reach, self.ridge, self.fit).move(z=-half(reach))
        if self.marks:
            body = body - self._ruler(reach)
            sides, down = self._measuring_holes(
                reach, rib_x + self.wall, rib_bottom - self.wall
            )
            body = body - sides - down
        return body

    # --- The parts -------------------------------------------------------------------

    def _t_with_guides(self, reach, rib_x, rib_top, rib_bottom):
        """The base with the guides on it.

        Two bars make a cross as thick as the base and the guides together. The top of
        the cross is cut off, and then the ribs of the panels are cut out. There only
        the base is left.

                   :         :
                   :         :             cut off, EDGE_LAND above the lying arm
         .--------'-----------'--------.   top
         |  lying     O                |
         '---------.         .---------'   bottom
                   | upright |
                   |         |
                   |         |
                   '---------'
        """
        arm_x = rib_x + self.wall
        top, bottom = rib_top + self.wall, rib_bottom - self.wall

        # Less than half the height of the lying arm, because a thin wall has no room
        # for 6.
        end_radius = cadmath.min(END_RADIUS, half(top - bottom) - 0.01)
        # 10, or less when the arms are short.
        straight = reach - cadmath.max(arm_x, -bottom)
        inner_radius = cadmath.min(10, straight - end_radius - 0.25)

        upright = self._bar(2 * arm_x, self.size, 0, end_radius)
        lying = self._bar(self.size, top - bottom, midpoint(top, bottom), end_radius)
        cross = upright + lying
        cross = cross.fillet(inner_radius, Edges.between(upright.side, lying.side))
        t = cross.split(Plane.XY.offset(top + EDGE_LAND)).negative

        ribs = self._ribs(reach, rib_x, rib_top, rib_bottom)
        guides = t - ribs
        # Round the sharp ends of the guides, where a rib leaves the round end of a bar.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        guides = guides.fillet(tip, Edges.between(upright.side, ribs.side))
        guides = guides.fillet(tip, Edges.between(lying.side, ribs.side))
        return guides + self._bushing_walls(rib_x, tip)

    def _bar(self, length, height, z, radius):
        """One arm, with round corners and its middle at `z`.

        The corners are rounded on the solid and not in the drawing. In a drawing,
        SolidCraft can lose them when you go from Small to Medium.
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            Rectangle(length, height).at(y=z)
        bar = drawing.extrude(-self.base - self.guide)
        return bar.fillet(radius, Edges.along())

    def _bushing_walls(self, rib_x, tip):
        r"""What the guides need more, for a wall around both bushings.

        `build` cuts the room for the bushings later. The right one is drawn, and
        mirrored to the left:

                rib_x
            Z     |    __2      higher than 1 and 2, the guide is wide enough
            |     | _-'   \
            |  O  1'       3    O: the bushing, on PIN_X
            |     |       /
            |     5   C  /      C: the middle of a small round, from 4 to 5
            |      \___.4

        In Small this round is the end of the guide. In the other sizes the guide goes
        on, and the round lies inside it.
        """
        radius = half(BUSHING_DIAMETER) + ROOM + self.wall
        # The small round touches the line at rib_x, and the large round from inside.
        # So C is `radius - tip` away from O.
        to_c = radius - tip
        right = rib_x + tip - PIN_X
        down = cadmath.sqrt(to_c * to_c - right * right)
        # From O through C to 4 is one straight line, as long as the radius.
        longer = radius / to_c

        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            wall = (
                Outline(rib_x, BUSHING_Z)  # 1
                # 30 degrees up from O
                .line_to(PIN_X + radius * sqrt(3) / 2, BUSHING_Z + half(radius))  # 2
                .arc_to(
                    PIN_X + right * longer,
                    BUSHING_Z - down * longer,
                    through=(PIN_X + radius, BUSHING_Z),  # 3
                )  # 4
                .arc_to(
                    rib_x,
                    BUSHING_Z - down,
                    through=(rib_x + tip, BUSHING_Z - down - tip),
                )  # 5
                .close()
            )
            wall.mirror(Axis.Y)
        return drawing.extrude(-self.base - self.guide)

    def _ribs(self, reach, rib_x, rib_top, rib_bottom):
        """What the ribs of the panels need. Beside it, the guides (#) are left.

        The right half is drawn, and mirrored to the left.

            Z
            |  ##################
            1-------------------2    rib_top
            |                   |    1 mm past the end of the arm, so that it
            |                   |    is open there
            |        .----------3    rib_bottom
            |       4###########
            |      |###              4: the round corner of the bay
            |      |##
            |      |##
            6------5
                 rib_x
        """
        past = reach + 1
        with Sketch(Plane.XZ) as drawing:
            right = (
                Outline(0, rib_top)  # 1
                .line_to(past, rib_top)  # 2
                .line_to(past, rib_bottom)  # 3
                .line_to(rib_x, rib_bottom, radius=BAY_RADIUS - self.fit)  # 4
                .line_to(rib_x, -past)  # 5
                .line_to(0, -past)  # 6
                .close()
            )
            right.mirror(Axis.Y)
        return drawing.extrude(-self.guide - 1)

    def _lean(self, rib_top):
        """What to cut away so that the guide around the edge leans outward.

        It gets 0.1 mm thinner for every millimeter, so that it finds the panel.

            Z
            |  the guide     __3
            |          __..--  |
            1----''''          |    rib_top
            |                  |
            5------------------4--- Y
        """
        past = self.guide + 1
        with Sketch(Plane.YZ) as drawing:
            (
                Outline(0, rib_top)  # 1
                .line_to(past, rib_top + 0.1 * past)  # 3
                .line_to(past, rib_top - 1)  # 4
                .line_to(0, rib_top - 1)  # 5
                .close()
            )
        return drawing.extrude(self.size + 2, centered=True)

    def _ruler(self, reach):
        """The lines on the back, all in one drawing.

        At every 10 mm the line is long, and halfway it is short. So each arm has two
        rows. Up there is no arm, and so no line:

             .    |    .    |    .  --+--  .    |    .    |    .
             |    |    |    |    |    |    |    |    |    |    |
             '    |    '    |    '   ---   '    |    '    |    '
                                    -----
            25   20   15   10    5    0    5   10   15   20   25     X in mm
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            middle_cross()
            lines_to_the_right(SHORT_LINE, 5, reach).mirror(Axis.Y)
            lines_to_the_right(LONG_LINE, 10, reach).mirror(Axis.Y)
            lines_down(SHORT_LINE, 5, reach)
            lines_down(LONG_LINE, 10, reach)
        return drawing.extrude(-line_depth(self.base))

    def _measuring_holes(self, reach, arm_x, bottom):
        """One row of holes on both sides of the lying arm, and two on the arm down.

                  Z
        ----------+----------- X
        2  1      |      1  2     the row to the right is made, and repeated to
                  |               the left
               1  |  1
               2  |  2            a Rectangular of 2 wide
        """
        hole = measuring_hole(self.base)
        count = holes_along(reach)
        beside = middle_of(arm_x)

        # Equally far from the side of the arm as the holes on the arm down.
        sides = hole.copy().at(x=FIRST_HOLE, z=bottom + (arm_x - beside))
        sides = sides.pattern(Linear(count, x=PITCH))
        # The last hole of the copy is as far to the left as the first one to the right.
        to_the_left = 2 * FIRST_HOLE + (count - 1) * PITCH
        sides = sides.pattern(Linear(2, x=-to_the_left))

        down = hole.copy().at(x=-beside, z=-FIRST_HOLE)
        down = down.pattern(Rectangular(2, count, x=2 * beside, z=-PITCH))
        return sides, down


model = EdgeCoupler()
