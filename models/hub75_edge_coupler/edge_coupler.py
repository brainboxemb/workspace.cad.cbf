"""The coupler at the edge of a display, where two HUB75 panels meet.

It is screwed on the back of the panels and keeps them in line.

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

The sizes of the panel, the screw holes, the pins and the ridge are in
`hub75_coupler_shared/`, because the other couplers need them too.
"""

from cbf import (
    Anchor,
    Axis,
    Cylinder,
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
        return body + ridge(reach, self.ridge, self.fit).move(z=-half(reach))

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
        body = t - ribs
        # Round the sharp ends of the guides, where a rib leaves the round end of a bar.
        # Less than half the wall, because a thin wall has no room for 1.5.
        tip = cadmath.min(1.5, half(self.wall) - 0.05)
        body = body.fillet(tip, Edges.between(upright.side, ribs.side))
        body = body.fillet(tip, Edges.between(lying.side, ribs.side))
        # After the fillets, because in Small these walls reach the ends of the guides.
        return body + (self._bushing_walls() - ribs)

    def _bar(self, length, height, z, radius):
        """One arm, with round corners and its middle at `z`.

        The corners are rounded on the solid and not in the drawing. In a drawing,
        SolidCraft can lose them when you go from Small to Medium.
        """
        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            Rectangle(length, height).at(y=z)
        bar = drawing.extrude(-self.base - self.guide)
        return bar.fillet(radius, Edges.along())

    def _bushing_walls(self):
        """A wall around both bushings, as thick as the guides.

        They are full cylinders here. `build` cuts the room for the bushings later.
        """
        wall = Cylinder(
            d=BUSHING_DIAMETER + 2 * (ROOM + self.wall),
            h=self.base + self.guide,
            axis=Axis.Y,
            anchor=Anchor.FRONT,
        )
        return wall.at(x=-PIN_X, y=-self.base, z=BUSHING_Z).pattern(BOTH_PINS)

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


model = EdgeCoupler()
