"""The coupler at the edge of a display, where two HUB75 panels meet.

It is screwed on the back of the panels and keeps them in line. On the back are a ruler
and measuring holes. The standard one has nothing to hold a tube of the frame. With
`tube` it gets a wall outside the display, with places for two tube clamps.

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
`hub75_coupler_shared/`. The other couplers need them too. So is what holds a clamp, in
`tube_clamp.py`.
"""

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
    END_MARGIN,
    FIRST_HOLE,
    LONG_LINE,
    PITCH,
    SHORT_LINE,
    holes_along,
    line_depth,
    lines_down,
    lines_to_the_right,
    lines_up,
    measuring_hole,
    middle_cross,
    middle_of,
)
from coupler_mounting import (
    BACK_CHAMFER,
    bushing_room,
    bushing_wall,
    pin,
    ridge,
    screw_hole,
    with_panel_pin_room,
)
from hub75_panel import (
    BAY_RADIUS,
    EDGE_RIB_BOTTOM,
    EDGE_RIB_TOP,
    EDGE_SCREW_Z,
    PANEL_PIN_PAST,
    PIN_X,
    PIN_Z,
    RIB_X,
    SCREW_X,
)
from tube_clamp import (
    EDGE_FRONT,
    FLOOR,
    clamp_room,
    finger,
    finger_window,
    receiver_groove,
    tube_rail,
    tube_room,
)

END_RADIUS = 6  # the round corners at the end of an arm
EDGE_LAND = 1  # how far the base goes on above the lying arm, in the middle
BUSHING_Z = EDGE_SCREW_Z - PIN_Z

# The wall for the tube clamps, above the lying arm. In the middle it is lower.
WALL_TOP, WALL_MIDDLE = 18, 12.8
WALL_RADIUS = 5

# From the left panel to the right one.
BOTH_SCREWS = Linear(2, x=2 * SCREW_X)
BOTH_PINS = Linear(2, x=2 * PIN_X)


def clamp_x(size):
    """How far a clamp is from the middle. On a short arm the clamps are closer."""
    return cadmath.min(20, half(size) - 14)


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
    tube = None  # "rail" (only for Medium) or "receiver", to hold two tube clamps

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
        if self.tube:
            body = self._hold_clamps(body, rib_top + self.wall)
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

        Two round rectangles make a cross, as thick as the base and the guides together.
        The top of the cross is cut off, and then the ribs of the panels are cut out.
        There only the base is left.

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

        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            upright = Rectangle(2 * arm_x, self.size, radius=end_radius)
            lying = Rectangle(self.size, top - bottom, radius=end_radius)
            upright + lying.at(y=midpoint(top, bottom))
        cross = drawing.extrude(-self.base - self.guide)
        # The sharp corners that are left are the four between the two rectangles.
        body = cross.fillet(inner_radius, Edges.along())
        body = body.split(Plane.XY.offset(top + EDGE_LAND)).negative
        body = body.chamfer(BACK_CHAMFER, Edges.around(cross.bottom))

        ribs = self._ribs(reach, rib_x, rib_top, rib_bottom)
        # Round the sharp ends of the guides, where a rib cuts the round end of an arm.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        room = with_panel_pin_room(ribs, self.base)
        body = (body - room).fillet(tip, Edges.between(cross.side, ribs.side))
        return body + self._bushing_walls(rib_x, tip)

    def _bushing_walls(self, rib_x, tip):
        """What the guides need more, for a wall around both bushings.

        `build` cuts the room for the bushings later.
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            bushing_wall(rib_x, BUSHING_Z, self.wall, tip).mirror(Axis.Y)
        walls = drawing.extrude(-self.base - self.guide)
        # They stick out a little below the lying arm, so there they need a chamfer too.
        return walls.chamfer(BACK_CHAMFER, Edges.around(walls.bottom))

    def _hold_clamps(self, body, top):
        """Add the wall outside the display, with the two places for a clamp.

        Seen from above, with the panels at the top:

               #    #############    #      as high as the guides
               #    #############    #
               # || ############# || #      a rail, or a groove with a click
            #############################
            #############################   the back
                 -clamp_x     clamp_x

        Seen from the right. The tube lies along X, in a round notch of the wall:

            Z
            .------.
            |     .'
            |    (    O       the tube
            |     `.
            |      |          here the guide around the edge begins
            +------'---- Y
        """
        clamps = clamp_x(self.size)
        both = Linear(2, x=2 * clamps)
        if self.tube == "rail":
            body = body + self._wall(top) - tube_room(2 * self.size)
            room = clamp_room(FLOOR).move(x=-clamps)
            rail = tube_rail().move(x=-clamps)
            return body - room.pattern(both) + rail.pattern(both)

        # The wall is wider, because its edges have to hold the clamp.
        body = body + self._wall(top, inside=3.2, outside=2, foot_radius=2.5)
        body = body - tube_room(2 * self.size)
        room = clamp_room(EDGE_FRONT).move(x=-clamps)
        groove = receiver_groove().move(x=-clamps)
        body = body - room.pattern(both) - groove.pattern(both)
        # The click.
        window = finger_window(self.base).move(x=-clamps)
        body = body - window.pattern(both)
        return body + finger(self.base).move(x=-clamps).pattern(both)

    def _wall(self, top, inside=0, outside=0, foot_radius=WALL_RADIUS):
        r"""The wall outside the display, on the guide around the edge.

        The right half is made, and mirrored to the left. All corners are round. The
        high part gets wider by `inside` to the middle, and by `outside` to the end. All
        of it, except the middle, goes along with the clamp.

            Z
            |        5-------4           WALL_TOP
            |       /         \
            7------6           \         WALL_MIDDLE
            |                   \
            |                    3---2   top of the guide, and the wall begins 1 mm
            0------------------------1   inside it, so that they become one solid
        """
        clamps = clamp_x(self.size)
        # On a short arm the foot of the wall stops before the round corner of the arm.
        end = cadmath.min(clamps + 14, half(self.size) - 2.7)
        foot = cadmath.min(clamps + 9.4 + outside, end - 1)
        foot_radius = cadmath.min(foot_radius, 1.09 * (end - foot))
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            (
                Outline(0, top - 1)  # 0
                .line_to(end, top - 1)  # 1
                .line_to(end, top)  # 2
                .line_to(foot, top, radius=foot_radius)  # 3
                .line_to(foot - 1.6, WALL_TOP, radius=WALL_RADIUS)  # 4
                .line_to(
                    clamps - 6.3 - inside, WALL_TOP, radius=WALL_RADIUS, name="top"
                )  # 5
                .line_to(clamps - 9.3 - inside, WALL_MIDDLE, radius=WALL_RADIUS)  # 6
                .line_to(0, WALL_MIDDLE)  # 7
                .close()
            )
        right = drawing.extrude(-self.base - self.guide)
        # From the top it goes on along the whole wall, up to the sharp corner at 2.
        right = right.chamfer(
            BACK_CHAMFER,
            Edges.between(right.bottom, right.face("top")),
            tangent_chain=True,
        )
        return right + right.mirror(Plane.YZ)

    def _ribs(self, reach, rib_x, rib_top, rib_bottom):
        """What the ribs of the panels need. Beside it, the guides (#) are left.

        The right half is drawn, and mirrored to the left.

            Z
            |  ##################
            1-------------------2    rib_top
            |                   |    past the end of the arm, so that it is open
            |                   |    there, and past the pin of the left panel
            |        .----------3    rib_bottom
            |       4###########
            |      |###              4: the round corner of the bay
            |      |##
            |      |##
            6------5
                 rib_x
        """
        past = cadmath.max(reach + 1, PANEL_PIN_PAST)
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
        rows. Up there is no arm, and so no line. Only the wall for the clamps has two:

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
            if self.tube:
                lines_up(SHORT_LINE, 5, WALL_MIDDLE + END_MARGIN)
                lines_up(LONG_LINE, 10, WALL_MIDDLE + END_MARGIN)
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
