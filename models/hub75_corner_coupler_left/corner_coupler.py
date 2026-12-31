"""The coupler at a corner of a display, where one HUB75 panel has its corner.

It is screwed on the back of the panel. This is the standard one, with a ruler and
measuring holes on the back. It has nothing to hold a tube of the frame.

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
`hub75_coupler_shared/`. The other couplers need them too.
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
from coupler_mounting import bushing_room, bushing_wall, pin, screw_hole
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
    SEAM,
)

OUTSIDE = 19.5  # length of the two short arms, which stick out of the display
END_RADIUS = 6  # the round corners at the end of an arm
BUSHING_Z = EDGE_SCREW_Z - PIN_Z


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

        body = body - bushing_room(self.guide + 1).at(x=PIN_X, z=BUSHING_Z)
        screw = screw_hole(self.base, self.screw)
        body = body - screw.at(x=SCREW_X, z=EDGE_SCREW_Z)
        body = body + pin().at(x=PIN_X, z=BUSHING_Z)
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

        Two bars make a cross as thick as the base and the guides together. Then the
        ribs of the panel are cut out, and there only the base is left.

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

        upright = self._bar((left, right), (-reach, OUTSIDE), end_radius)
        lying = self._bar((-OUTSIDE, reach), (bottom, top), end_radius)
        cross = upright + lying
        cross = cross.fillet(inner_radius, Edges.between(upright.side, lying.side))

        ribs = self._ribs(reach, rib_left, rib_right, rib_top, rib_bottom)
        guides = cross - ribs
        # Round the sharp ends of the guides, where a rib leaves the round end of a bar.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        guides = guides.fillet(tip, Edges.between(upright.side, ribs.side))
        guides = guides.fillet(tip, Edges.between(lying.side, ribs.side))
        return guides + self._bushing_walls(rib_left, rib_right, tip)

    def _bar(self, x, z, radius):
        """One bar of the cross, from and to these `x` and `z`, with round corners.

        The corners are rounded on the solid and not in the drawing. In a drawing,
        SolidCraft can lose them when you go from Small to Medium.
        """
        (left, right), (bottom, top) = x, z
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            bar = Rectangle(right - left, top - bottom)
            bar.at(midpoint(left, right), midpoint(bottom, top))
        return drawing.extrude(-self.base - self.guide).fillet(radius, Edges.along())

    def _bushing_walls(self, rib_left, rib_right, tip):
        r"""What the guides need more, for a wall around the bushing.

        `build` cuts the room for the bushing later. To the right that is the same as in
        the edge coupler. To the left only a small piece sticks out of the guide:

                1 rib_left
              / |
             2  |    O     O: the bushing, on PIN_X
              \ |
                3
        """
        radius = half(BUSHING_DIAMETER) + ROOM + self.wall
        aside = PIN_X - rib_left
        up = cadmath.sqrt(radius * radius - aside * aside)
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            bushing_wall(rib_right, BUSHING_Z, self.wall, tip)
            (
                Outline(rib_left, BUSHING_Z + up)  # 1
                .arc_to(
                    rib_left,
                    BUSHING_Z - up,
                    through=(PIN_X - radius, BUSHING_Z),  # 2
                )  # 3
                .close()
            )
        return drawing.extrude(-self.base - self.guide)

    def _ribs(self, reach, rib_left, rib_right, rib_top, rib_bottom):
        """What the ribs of the panel need. Beside it, the guides (#) are left.

             Z
             |######################
           ##1---------------------2    rib_top
           ##|                     |    1 mm past the end of the arm, so that it
           ##|                     |    is open there
           ##|        .------------3    rib_bottom
           ##|       4#############
           ##|      |###                4: the round corner of the bay
           ##|      |##
           ##6------5
        rib_left  rib_right
        """
        past = reach + 1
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
