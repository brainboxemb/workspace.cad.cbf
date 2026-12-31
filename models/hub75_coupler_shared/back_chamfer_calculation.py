"""What the chamfer around the back takes off every coupler. It needs no CAD program.

    python models/hub75_coupler_shared/back_chamfer_calculation.py

A chamfer of `C` takes a small triangle off the outline of the back:

    C^2 / 2 for every millimeter of the outline, minus C^3 / 3 for how much it turns

A round corner turns by half its angle, in radians. A sharp corner turns by the tangent
of half its angle. A corner to the inside counts the other way. The numbers do not come
from the models, so they check the models.

It is for Medium and Large. In Small some lines of the ruler run over the edge, and
there they took off a part already.
"""

from math import acos, atan2, hypot, pi, sqrt, tan

C = 0.5
OUTSIDE = 19.5  # the short arms of the corner coupler
BUSHING = (8, -19)  # its middle, on the edge and the corner coupler


class Outline:
    """The length of an outline, and how much it turns."""

    def __init__(self, length=0.0, turns=0.0):
        self.length, self.turns = length, turns

    def add(self, length=0.0, turns=0.0):
        self.length += length
        self.turns += turns

    def round_corner(self, radius, angle=pi / 2, inward=False):
        """Make a sharp corner round, between two lines that were counted in full."""
        self.length -= 2 * radius * tan(angle / 2) - radius * angle
        self.turns += -angle / 2 if inward else angle / 2

    def volume(self):
        return self.length * C**2 / 2 - self.turns * C**3 / 3


def sizes(size, wall):
    """Return half the width of the arm down, the top and bottom of the lying arm."""
    return 12.8765625 + wall, wall - 1.145, -11.1352578125 - wall


def around_bushing(outline, side, bottom, inner, wall):
    """Go around the wall of a bushing, which sticks out below the lying arm.

    It comes in place of a part of the round inner corner, and of the side of the arm.
    """
    x, z = BUSHING
    radius = 7.45 + wall
    # The middle of the inner corner, seen from the bushing.
    to_x, to_z = side + inner - x, bottom - inner - z
    far = hypot(to_x, to_z)
    # Where the two circles meet: the angles at the bushing and at the inner corner.
    at_bushing = acos((far**2 + radius**2 - inner**2) / (2 * far * radius))
    at_corner = acos((far**2 + inner**2 - radius**2) / (2 * far * inner))
    start = atan2(to_z, to_x) + at_bushing
    # The part of the inner corner that goes, down to the side of the arm.
    gone = atan2(to_z, to_x) - at_corner
    gone = -gone if gone < 0 else 0
    down = acos((side - x) / radius)  # where the circle meets the side of the arm
    below = (bottom - inner) - (z - sqrt(radius**2 - (side - x) ** 2))
    outline.add(radius * (start + down) - inner * gone - below)
    # The circle and the two sharp corners at its ends, instead of the inner corner.
    first = pi / 2 - down
    second = start + down + gone - first
    outline.add(turns=(start + down + gone) / 2 - tan(first / 2) - tan(second / 2))


def center(size=80, wall=4):
    arm_x, arm_z = 12.8765625 + wall, 10.2409375 + wall
    inner = min(10, size / 2 - max(arm_x, arm_z) - 6.25)
    outline = Outline(4 * size)
    for _ in range(8):
        outline.round_corner(6)
    for _ in range(4):
        outline.round_corner(inner, inward=True)
    return outline.volume()


def corner(size=80, wall=4):
    right, top, bottom = sizes(size, wall)
    left = 1.15 - wall
    inner = min(10, size / 2 - max(right, -bottom) - 6.25, OUTSIDE - top - 6.25)
    inner = min(inner, OUTSIDE + left - 6.25)
    outline = Outline(4 * (OUTSIDE + size / 2))
    for _ in range(8):
        outline.round_corner(6)
    for _ in range(4):
        outline.round_corner(inner, inward=True)
    around_bushing(outline, right, bottom, inner, wall)
    return outline.volume()


def edge(size=80, wall=4, tube=None):
    """Add up the right half, from the middle at the top to the middle below."""
    side, top, bottom = sizes(size, wall)
    reach = size / 2
    inner = min(10, reach - max(side, -bottom) - 6.25)
    outline = Outline()
    if tube:
        clamps = min(20, reach - 14)
        inside, outside, foot_radius = (
            (3.2, 2, 2.5) if tube == "receiver" else (0, 0, 5)
        )
        end = min(clamps + 14, reach - 2.7)
        foot = min(clamps + 9.4 + outside, end - 1)
        foot_radius = min(foot_radius, 1.09 * (end - foot))
        points = [
            (0, 12.8),
            (clamps - 9.3 - inside, 12.8),
            (clamps - 6.3 - inside, 18),
            (foot - 1.6, 18),
            (foot, top),
            (reach, top),
        ]
        inward = (True, False, False, True)
        for before, after in zip(points, points[1:], strict=False):
            outline.add(hypot(after[0] - before[0], after[1] - before[1]))
        corners = zip(points, points[1:], points[2:], strict=False)
        radii = (5, 5, 5, foot_radius)
        for (a, b, c), radius, goes_in in zip(corners, radii, inward, strict=True):
            first = atan2(b[1] - a[1], b[0] - a[0])
            angle = abs(atan2(c[1] - b[1], c[0] - b[0]) - first)
            outline.round_corner(radius, angle, goes_in)
    else:
        # The base goes on 1 mm above the lying arm, inside the round inner corner.
        angle = acos((inner - 1) / inner)
        outline.add(side + inner - sqrt(inner**2 - (inner - 1) ** 2))
        outline.add(inner * angle, tan(angle / 2) - angle / 2)
        outline.add(reach - side - inner)
    # The end of the lying arm, the inner corner, and the arm down.
    outline.add(top - bottom + reach - side + bottom + reach + side)
    for _ in range(3):
        outline.round_corner(6)
    outline.round_corner(inner, inward=True)
    around_bushing(outline, side, bottom, inner, wall)
    return 2 * outline.volume()


if __name__ == "__main__":
    print("mm3 less             Medium     Large")
    for name, make in (
        ("center", center),
        ("corner", corner),
        ("edge", edge),
        ("edge, tube rail", lambda *a: edge(*a, "rail")),
        ("edge, tube receiver", lambda *a: edge(*a, "receiver")),
    ):
        taken = (make(*size) for size in ((80, 4), (100, 6)))
        print(f"{name:<19}" + "".join(f"{one:8.3f}  " for one in taken))
