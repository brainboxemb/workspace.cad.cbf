"""The coupler in the middle of a display, where the corners of four HUB75 panels meet.

It is screwed on the back of the panels and keeps them in line. In the CAD program you
choose the size: Small, Medium or Large.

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

---
title: HUB75 center coupler
source: "`hub75_frame_coupler`, variant Center, in the CBPF catalog"
waits_for_cbf:
  - >-
    The measuring holes have a step in place of a tapered bottom. Their number follows
    the size of the coupler, and CBF can only do that for a drawing that you cut away.
  - >-
    The corners of the cross are rounded on the solid, not in the drawing. In a drawing,
    SolidCraft loses them when you go from Small to Medium.
expected:
  solids: 1
  volume: 17616.3677
  minimum: [-40, -3, -40]
  maximum: [40, 6, 40]
  reason: >-
    For Medium. The CBPF catalog measured 17601.7069 on the coupler with tapered holes.
    The step in each of the 16 holes leaves 0.9163 mm³ more, calculated by hand.
"""

from cbf import (
    Anchor,
    Axis,
    Circle,
    Circular,
    Configuration,
    Configurations,
    Cylinder,
    Edges,
    Linear,
    Outline,
    Parameter,
    Plane,
    Rectangle,
    Rectangular,
    Sketch,
    Solid,
    cadmath,
    component,
)

# --- The back of a panel -------------------------------------------------------------
# These sizes belong to the panel, so they are the same for every size of coupler.
#
# Each panel has a rib along its edges, and beside it a bay with round corners. The
# guides of the coupler stand in the bays, against the ribs. The corner of one panel:
#
#     Z
#     |       |
#     |  rib  |     bay
#     |       |
#     |        `.             the corner of the bay: BAY_RADIUS
#     |          `--------
#     |             rib       RIB_Z high
#     +------------------- X
#       RIB_X
#       wide
#
RIB_X = 12.6265625
RIB_Z = 9.9909375
BAY_RADIUS = 4.990625

# Close to the middle are two screws, and two bushings with a hole for a pin.
SCREW_X = 8
PIN_X = 8
PIN_Z = 11
BUSHING_DIAMETER = 14
SCREW_TUBE_DIAMETER = 8.5  # a tube around the screw sticks out of the panel
SCREW_TUBE_HEIGHT = 0.9
ROOM = 0.45  # free space around the bushings and the tubes

END_RADIUS = 6  # the round corners at the end of an arm of the coupler

# --- The ruler on the back -----------------------------------------------------------
PITCH = 10  # from one long line to the next, and from hole to hole
END_MARGIN = 4  # stay this far from the end of an arm
LINE_WIDTH = 0.8
HOLE_DIAMETER = 3

# The screws, pins and bushings are there twice: also half a turn further.
BOTH_SIDES = Circular(2, axis=Axis.Y)


@component(name="Center coupler", color="#b80d0a")
class CenterCoupler(Solid):
    """A cross that joins four panels."""

    size = 80  # length of each arm, from end to end
    wall = 4  # thickness of the guides
    base = 3  # thickness of the cross
    guide = 6  # how far the guides go into the panels
    fit = 0.25  # space between the coupler and the panels
    screw = 3.4  # hole for an M3 screw
    ridge = 4  # how far the ridge goes between the panels
    marks = True  # the ruler and the measuring holes on the back

    def build(self):
        body = self._cross_with_guides() - self._bushings() - self._screw_holes()
        body = body + self._pins() + self._ridge()
        if self.marks:
            body = body - self._ruler() - self._measuring_holes()
        return body

    # --- Sizes that follow from the others -------------------------------------------

    @property
    def _half(self):
        """From the middle to the end of an arm."""
        return self.size / 2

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
        tip = cadmath.min(1.5, self.wall / 2 - 0.05)
        for bar in (upright, lying):
            body = body.fillet(tip, Edges.between(bar.side, ribs.side))
        return body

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

    def _bushings(self):
        """Room for the two bushings, which two of the four guides would touch."""
        bushing = Cylinder(
            d=BUSHING_DIAMETER + 2 * ROOM,
            h=self.guide + 1,
            axis=Axis.Y,
            anchor=Anchor.FRONT,
        )
        return bushing.at(x=-PIN_X, z=PIN_Z).pattern(BOTH_SIDES)

    def _screw_holes(self):
        """The holes for the two screws, each turned around its own axis.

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
        back = -self.base
        screw_radius = self.screw / 2
        tube_radius = SCREW_TUBE_DIAMETER / 2 + ROOM
        with Sketch(Plane.XY) as half:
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
        return half.revolve(Axis.Y).at(x=SCREW_X).pattern(BOTH_SIDES)

    def _pins(self):
        """The two pins that go into the bushings, each on a wide foot.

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
        with Sketch(Plane.XY) as half:
            (
                Outline(0, 0)  # 1
                .right(foot_radius)  # 2
                .up(foot_height)  # 3
                .left(foot_radius - pin_radius)  # 4
                .up(pin_height)  # 5
                .left(pin_radius)  # 6
                .close()
            )
        return half.revolve(Axis.Y).at(x=-PIN_X, z=PIN_Z).pattern(BOTH_SIDES)

    def _ridge(self):
        r"""The ridge in the seam between the panels, over the full height of the cross.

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
        foot_width = 2.8 - 2 * self.fit  # the seam is 2.8 wide
        # Both sides come 0.1 mm in for every millimeter of height.
        top_width = foot_width - 2 * 0.1 * self.ridge

        with Sketch(Plane.XZ.offset(sink)) as foot:
            Rectangle(foot_width, self.size, radius=_almost_round(foot_width))
        with Sketch(Plane.XZ.offset(-self.ridge - sink)) as top:
            Rectangle(top_width, self.size, radius=_almost_round(top_width))
        return foot.loft(top)

    def _ruler(self):
        """The lines on the back: a cross in the middle, and a line for every 5 mm.

        The right half of the arm along X:

              |
            --+--   O    .    |    .    |    .
              |          |    |    |    |    |
                         '    |    '    |    '
              0     8    15   20   25   30   35       X in mm
                  screw

        At every 10 mm the line is long, and halfway it is short. Along Z the first line
        is at 5 mm. Along X it is at 15 mm, because the screw is before it.
        """
        short, long = 2.2, 4
        # A line has a number: 1 is at 5 mm, 2 at 10 mm. This is the last one on an arm.
        step = PITCH / 2
        last = cadmath.floor((self._half - END_MARGIN - LINE_WIDTH / 2) / step)

        def every_other(first):
            """How many lines there are from number `first`, with steps of two."""
            return cadmath.floor((last - first) / 2) + 1

        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            Rectangle(6, LINE_WIDTH)
            Rectangle(LINE_WIDTH, 6)
            for side in (-1, 1):
                for first, length in ((3, short), (4, long)):
                    line = Rectangle(LINE_WIDTH, length).at(x=side * first * step)
                    line.pattern(Linear(every_other(first), x=side * PITCH))
                for first, length in ((1, short), (2, long)):
                    line = Rectangle(length, LINE_WIDTH).at(y=side * first * step)
                    line.pattern(Linear(every_other(first), y=side * PITCH))
        return drawing.extrude(-0.4)

    def _measuring_holes(self):
        """Blind holes on the back at every 10 mm, in two rows on each arm.

        Cut through one hole, with the back at the bottom:

                 .--.
               .-'  '-.       2 wide, up to 2 mm deep
               |      |       3 wide, up to 0.5 mm less deep
            ---'      '---    the back
        """
        # A thin base gets less deep holes, so that a floor of at least 0.7 is left.
        depth = cadmath.min(2, self.base - 0.7)
        step = cadmath.min(0.5, depth / 2)
        return self._holes(HOLE_DIAMETER, depth - step) + self._holes(2, depth)

    def _holes(self, diameter, depth):
        """All measuring holes, with one diameter and one depth."""
        # The first hole is at 20 mm, because the screws and the pins are before it.
        room = self._half - END_MARGIN - HOLE_DIAMETER / 2
        count = cadmath.floor(room / PITCH) - 1
        # Each row lies halfway between the middle and the side of the arm, on a
        # multiple of 2.5 mm.
        row_x = cadmath.round(self._arm_x / 2 / 2.5) * 2.5
        row_z = cadmath.round(self._arm_z / 2 / 2.5) * 2.5

        with Sketch(Plane.XZ.offset(self.base)) as drawing:
            for side in (-1, 1):
                first, step = side * 2 * PITCH, side * PITCH
                lying = Circle(d=diameter).at(first, -row_z)
                lying.pattern(Rectangular(count, 2, x=step, y=2 * row_z))
                upright = Circle(d=diameter).at(-row_x, first)
                upright.pattern(Rectangular(2, count, x=2 * row_x, y=step))
        return drawing.extrude(-depth)


def _in_four_quarters(shape):
    """Draw the mirror images of a shape in the first quarter of a sketch."""
    left = shape.mirror(Axis.Y)
    shape.mirror(Axis.X)
    left.mirror(Axis.X)


def _almost_round(width):
    """The largest radius for the ends of a strip, but at most 1."""
    return cadmath.min(1, width / 2 - 0.01)


# --- The sizes that you can change in the CAD program --------------------------------
size = Parameter(80)
wall = Parameter(4)
base = Parameter(3)
guide = Parameter(6)

model = Configurations(
    CenterCoupler(size=size, wall=wall, base=base, guide=guide),
    Configuration("Small", size=60, wall=2, base=2, guide=4),
    Configuration("Medium"),
    Configuration("Large", size=100, wall=6, base=4, guide=10),
    active="Medium",
)
