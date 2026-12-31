"""The coupler at a corner of a display, where one HUB75 panel has its corner.

It is screwed on the back of the panel. On the back are a ruler and measuring holes. The
standard one has nothing to hold a tube of the frame. With `tube` there is a place for
a tube clamp in the arm up.

How it lies: the panel touches the plane Y = 0, with X to the right and Z up. The left
coupler is drawn, and the right one is its mirror image. X = 0 and Z = 0 are the outside
of the panel, so it is at +X and -Z. The base is behind it, at -Y. What goes into the
panel is at +Y.

    Seen from the back:                Seen from the right:

              Z                                Z
            .-|-----.                        .-|------.
            | |     |                        | |      |  full, because there is
       .----' |     '---------.              | |      |  no panel
       |      O---------------|--- X         | O------'-- Y
       |        o  screw      |              |    |______
       '----.       .---------'              |    |______|  guide in the bay
            |   o   |                        |    |==.
            |  pin  |                        |    |__|   pin
            |       |                        |    |
            '-------'                        '----'
                                              base

The sizes of the panel, the screw hole and pin, and the marks on the back are in
`hub75_coupler_shared/`. The other couplers need them too. So is what holds a clamp, in
`tube_clamp.py`.
"""

from cbf import (
    Edges,
    Linear,
    Outline,
    Parameter,
    Plane,
    Rectangle,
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
    lines_to_the_left,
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
    screw_hole,
    with_panel_pin_room,
)
from hub75_panel import (
    BAY_RADIUS,
    EDGE_RIB_BOTTOM,
    EDGE_RIB_TOP,
    EDGE_SCREW_Z,
    PANEL_PIN_PAST,
    PANEL_PIN_X,
    PIN_X,
    PIN_Z,
    RIB_X,
    SCREW_X,
    SEAM,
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

OUTSIDE = 19.5  # length of the two short arms, which stick out of the display
END_RADIUS = 6  # the round corners at the end of an arm
BUSHING_Z = EDGE_SCREW_Z - PIN_Z
CLAMP_X = 7  # the middle of the arm up


@component(name="Corner coupler", color="#b80d0a")
class CornerCoupler:
    """A cross with two long arms on the panel, and two short ones outside it.

    Open this file, and you can change these sizes in the CAD program.
    """

    size = Parameter(80)  # twice the length of a long arm
    wall = Parameter(4)  # thickness of the guides
    base = Parameter(3)  # thickness of the cross
    guide = Parameter(6)  # how far the guides go into the panel
    fit = Parameter(0.25)  # space between the coupler and the panel
    screw = Parameter(3.4)  # hole for an M3 screw
    right = False  # the mirror image, for the other corner
    marks = True  # the ruler and the measuring holes on the back
    tube = None  # "rail" (only for Medium) or "receiver", to hold a tube clamp

    def build(self):
        # Sizes that follow from the others.
        reach = half(self.size)  # from the middle to the end of a long arm
        # The room for the ribs of the panel.
        rib_left = half(SEAM) - self.fit
        rib_right = RIB_X + self.fit
        rib_top = EDGE_RIB_TOP + self.fit
        rib_bottom = EDGE_RIB_BOTTOM - self.fit

        body = self._cross_with_guides(reach, rib_left, rib_right, rib_top, rib_bottom)
        body = body - self._lean(reach, rib_left, rib_top)

        body = body - self._bushing_room(rib_left)
        screw = screw_hole(self.base, self.screw)
        body = body - screw.at(x=SCREW_X, z=EDGE_SCREW_Z)
        body = body + pin().at(x=PIN_X, z=BUSHING_Z)
        if self.tube:
            body = self._hold_clamp(body)
        if self.marks:
            body = body - self._ruler(reach)
            beside, down = self._measuring_holes(
                reach, rib_right + self.wall, rib_bottom - self.wall
            )
            body = body - beside - down
        if self.right:
            body = body.mirror(Plane.YZ)
        return body

    # --- The parts -------------------------------------------------------------------

    def _cross_with_guides(self, reach, rib_left, rib_right, rib_top, rib_bottom):
        """The base with the guides on it.

        Two round rectangles make a cross, as thick as the base and the guides together.
        Then the ribs of the panel are cut out, and there only the base is left.

                left      right
                  .---------.              OUTSIDE
                  |         |
         .--------'         '--------.     top
         |  lying                    |
         '--------.         .--------'     bottom
                  | upright |
                  |         |
                  '---------'              -reach
        -OUTSIDE                   reach
        """
        left, right = rib_left - self.wall, rib_right + self.wall
        top, bottom = rib_top + self.wall, rib_bottom - self.wall

        # Less than half the width of an arm, because a thin wall has no room for 6.
        narrow = cadmath.min(right - left, top - bottom)
        end_radius = cadmath.min(END_RADIUS, half(narrow) - 0.01)
        # 10, or less when an arm is short.
        long_arm = reach - cadmath.max(right, -bottom)
        short_arm = OUTSIDE - cadmath.max(-left, top)
        straight = cadmath.min(long_arm, short_arm)
        inner_radius = cadmath.min(10, straight - end_radius - 0.25)

        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            upright = Rectangle(right - left, OUTSIDE + reach, radius=end_radius)
            lying = Rectangle(OUTSIDE + reach, top - bottom, radius=end_radius)
            upright.at(midpoint(left, right), midpoint(-reach, OUTSIDE))
            lying.at(midpoint(-OUTSIDE, reach), midpoint(bottom, top))
            upright + lying
        cross = drawing.extrude(-self.base - self.guide)
        # The sharp corners that are left are the four between the two rectangles.
        body = cross.fillet(inner_radius, Edges.along())
        body = body.chamfer(BACK_CHAMFER, Edges.around(cross.bottom))

        ribs = self._ribs(reach, rib_left, rib_right, rib_top, rib_bottom)
        # Round the sharp ends of the guides, where a rib cuts the round end of an arm.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        room = ribs
        if self.right:
            # The right corner is at a left panel, which has a pin. This is drawn as the
            # left corner, and `build` mirrors it. So here the pin is at the other side.
            room = with_panel_pin_room(ribs, self.base, x=-PANEL_PIN_X)
        body = (body - room).fillet(tip, Edges.between(cross.side, ribs.side))
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            bushing_wall(rib_right, BUSHING_Z, self.wall, tip)
        # `build` cuts the room for the bushing later.
        around = drawing.extrude(-self.base - self.guide)
        # It sticks out a little below the lying arm, so there it needs a chamfer too.
        return body + around.chamfer(BACK_CHAMFER, Edges.around(around.bottom))

    def _bushing_room(self, rib_left):
        r"""What to cut away for the bushing. It stops at the wall around the panel.

        The whole round would go 0.6 mm into that wall, which has to go on straight:

               rib_left
             ##|  _
             ##|/   `.
             ##|  O   |     O: the bushing, on PIN_X
             ##|\ _ .'
             ##|
        """
        room = bushing_room(self.guide + 1).at(x=PIN_X, z=BUSHING_Z)
        return room.split(Plane.YZ.offset(rib_left)).positive

    def _hold_clamp(self, body):
        """Make the place for a clamp in the arm up, and room for the tube.

        Seen from the right. The tube lies along X, in a round notch of the arm:

            Z
            .------.
            |     .'          the clamp slides down between two walls,
            |    (    O       and holds the tube O
            |     `.
            |      |          here the guide around the panel begins
            +------'---- Y
        """
        body = body - tube_room(2 * self.size)
        if self.tube == "rail":
            body = body - clamp_room(FLOOR).move(x=CLAMP_X)
            return body + tube_rail().move(x=CLAMP_X)
        body = body - clamp_room(EDGE_FRONT).move(x=CLAMP_X)
        body = body - receiver_groove().move(x=CLAMP_X)
        # The click.
        body = body - finger_window(self.base).move(x=CLAMP_X)
        return body + finger(self.base).move(x=CLAMP_X)

    def _ribs(self, reach, rib_left, rib_right, rib_top, rib_bottom):
        """What the ribs of the panel need. Beside it, the guides (#) are left.

             Z
             |######################
           ##1---------------------2    rib_top
           ##|                     |    past the end of the arm, so that it is open
           ##|                     |    there, and past the pin of a left panel
           ##|        .------------3    rib_bottom
           ##|       4#############
           ##|      |###                4: the round corner of the bay
           ##|      |##
           ##6------5
        rib_left  rib_right
        """
        past = cadmath.max(reach + 1, PANEL_PIN_PAST)
        with Sketch(Plane.XZ) as drawing:
            (
                Outline(rib_left, rib_top)  # 1
                .line_to(past, rib_top)  # 2
                .line_to(past, rib_bottom)  # 3
                .line_to(rib_right, rib_bottom, radius=BAY_RADIUS - self.fit)  # 4
                .line_to(rib_right, -past)  # 5
                .line_to(rib_left, -past)  # 6
                .close()
            )
        return drawing.extrude(-self.guide - 1)

    def _lean(self, reach, rib_left, rib_top):
        """What to cut away so that the two guides around the panel lean outward.

        They get 0.1 mm thinner for every millimeter, so that they find the panel. It is
        a loft from the base to past the guides, and there it is larger to the left and
        to the top. The other sides lie in the room for the ribs:

            1------------2    the outside of the panel
            |  5---------3
            |  |
            |  |
            6--4
        """
        past = self.guide + 1
        with Sketch(Plane.XZ) as foot:
            _angle(rib_left, rib_top, reach + 1)
        with Sketch(Plane.XZ.offset(-past)) as end:
            _angle(rib_left - 0.1 * past, rib_top + 0.1 * past, reach + 1)
        return foot.loft(end)

    def _ruler(self, reach):
        """The lines on the back, all in one drawing.

        At every 10 mm the line is long, and halfway it is short. So each arm has two
        rows. To the left and up they are shorter, as the arms are.
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            middle_cross()
            lines_to_the_right(SHORT_LINE, 5, reach)
            lines_to_the_right(LONG_LINE, 10, reach)
            lines_down(SHORT_LINE, 5, reach)
            lines_down(LONG_LINE, 10, reach)
            lines_up(SHORT_LINE, 5, OUTSIDE)
            lines_up(LONG_LINE, 10, OUTSIDE)
            lines_to_the_left(SHORT_LINE, 5, OUTSIDE)
            lines_to_the_left(LONG_LINE, 10, OUTSIDE)
        return drawing.extrude(-line_depth(self.base))

    def _measuring_holes(self, reach, right, bottom):
        """One row of holes on each long arm.

          Z
          |
        --+------------- X
          |       1  2
          |  1
          |  2
        """
        hole = measuring_hole(self.base)
        count = holes_along(reach)
        # On both arms equally far from the side that lies on the panel.
        narrow = cadmath.min(right, -bottom)
        from_side = narrow - middle_of(narrow)

        beside = hole.copy().at(x=FIRST_HOLE, z=bottom + from_side)
        down = hole.copy().at(x=right - from_side, z=-FIRST_HOLE)
        return (
            beside.pattern(Linear(count, x=PITCH)),
            down.pattern(Linear(count, z=-PITCH)),
        )


def _angle(left, top, past):
    """Draw an L that goes to `past`, 1 mm wide or a little more. See `_lean`."""
    inner_x, inner_z = half(SEAM) + 1, EDGE_RIB_TOP - 1
    (
        Outline(left, top)  # 1
        .line_to(past, top)  # 2
        .line_to(past, inner_z)  # 3
        .line_to(inner_x, inner_z)  # 5
        .line_to(inner_x, -past)  # 4
        .line_to(left, -past)  # 6
        .close()
    )


model = CornerCoupler()
