"""The calculations behind the couplers with a tube receiver. They need no CAD program.

    python models/hub75_coupler_shared/tube_receiver_calculation.py

They are for the size Medium, and `design.md` in the folder of each coupler says what
they mean. The volume begins at the coupler of CBPF, with its own smaller groove, and
adds what changed. It does not come from the model, so it checks the model.
"""

from bisect import bisect_right
from math import acos, atan2, cos, hypot, pi, sin, sqrt, tan

STEPS = 200000
TURN = tan(pi / 8)
# What the chamfers at the ends of the rail take, from `rail_ends` in the calculation of
# the clamp.
RAIL_ENDS = 0.8457

FRONT = 3.25  # the front of the arm of the coupler of CBPF
GUIDE = 6  # the front of the guides, and now of the wall
FLOOR_Z = 1.8  # here the grooves begin
WALL_FOOT = 2.855  # the top of the guide on which the wall stands
# What the groove of CBPF took from the arm up, as an area seen from above.
OLD_GROOVE = (25 - 24.0593) * 14.95


# --- The groove and the window for the finger -----------------------------------------


def groove_width(deep, clearance=0.2):
    """Half the width of the new groove, at `deep` below its front.

    It is the outline of the rail, with the clearance added to every side. So the
    corners are round with 0.3 in the neck, and with the clearance more in the others.
    """
    neck, wide, bottom = 4.8 + clearance, 6 + clearance, 3.3 + clearance
    straight = 1.3 - clearance * TURN  # to where the slope begins
    small, large = 0.3, 0.3 + clearance
    if deep < small:
        return neck + small - sqrt(small**2 - (small - deep) ** 2)
    if deep <= straight - small * TURN:
        return neck
    if deep <= straight + small * TURN * sqrt(0.5):
        out = deep - straight + small * TURN
        return neck + small - sqrt(small**2 - out**2)
    slope_end = straight + 1.2 + large * TURN
    if deep < slope_end - large * sqrt(0.5):
        return neck + deep - straight
    if deep < slope_end:
        return wide - large + sqrt(large**2 - (deep - slope_end) ** 2)
    if deep < bottom - large:
        return wide
    return wide - large + sqrt(max(0, large**2 - (deep - bottom + large) ** 2))


SLICE = (3.5 - 0.2) / 40000
WIDTHS = sorted(groove_width(0.2 + (i + 0.5) * SLICE) for i in range(40000))


def groove_depth(aside):
    """How much the room and the groove take behind FRONT, `aside` of the middle."""
    aside = abs(aside)
    room = FRONT - 2.3 if aside <= 6.25 else 0
    return room + SLICE * (len(WIDTHS) - bisect_right(WIDTHS, aside))


def finger():
    """Return the finger with its nub and its round foot, minus its window."""
    window = 7.6 * 13.5 * 2  # behind the floor of the groove
    nub = 1.8 * 0.6 + 1.8 * 2.2 / 2
    foot = 0.25 * (1 - pi / 4)
    return 6 * (1 * 12 + nub + foot) - window


def stretch_of_finger(thickness, length=8.7, aside=0.6):
    """Return the stretch in % of a straight finger that bends `aside` at its nub."""
    return 100 * 1.5 * thickness * aside / length**2


# --- The test piece ---------------------------------------------------------------


def test_piece():
    """Return the volume of the test piece: the block and the rail."""
    grooves = 0
    for clearance in (0.1, 0.15, 0.2, 0.25, 0.3):
        step = (3.3 + clearance - 0.2) / 40000
        grooves += (
            2
            * step
            * sum(groove_width(0.2 + (i + 0.5) * step, clearance) for i in range(40000))
        )
    dots = 15 * pi * 0.6**2 * 0.5
    round_corners = 2 * (TURN - pi / 8) * (0.25 - 0.09)
    rail = 12 * 3.3 - 2 * (1.2 * 1.3 + 0.72) + round_corners
    rail = 20 * (rail + 12 * 4 - 0.2**2) - RAIL_ENDS
    return 12 * (84 * 6 - grooves) - dots + rail


# --- The corner coupler ---------------------------------------------------------------


def corner():
    """Return the volume of the corner coupler."""
    left, right = -2.85, 16.8765625  # the sides of the arm up
    volume = 11043.5690
    step = 16 / STEPS
    for i in range(STEPS):
        aside = -8 + (i + 0.5) * step
        x = 7 + aside
        # The arm goes to 19.5, with round corners of 6.
        corner = max(0, left + 6 - x, x - right + 6)
        height = 19.5 - 6 + sqrt(36 - corner**2) - FLOOR_Z
        old = 3.8 if abs(aside) < 6.25 else 0
        volume += (old - groove_depth(aside)) * height * step
    # A slit takes the end of a line of the ruler, which is then not cut out twice.
    return volume - OLD_GROOVE + finger() + 0.032


# --- The edge coupler -----------------------------------------------------------------


def heights(points, radii):
    """Return the height of a line with round corners, at STEPS places on X."""
    line = [points[0]]
    corners = zip(points, points[1:], points[2:], radii, strict=False)
    for before, corner, after, radius in corners:
        ways = []
        for end in (before, after):
            way = end[0] - corner[0], end[1] - corner[1]
            ways.append([one / hypot(*way) for one in way])
        (ax, ay), (bx, by) = ways
        angle = acos(ax * bx + ay * by)
        along, far = radius / tan(angle / 2), radius / sin(angle / 2)
        size = hypot(ax + bx, ay + by)
        x, y = (
            corner[0] + (ax + bx) / size * far,
            corner[1] + (ay + by) / size * far,
        )
        begin = atan2(corner[1] + ay * along - y, corner[0] + ax * along - x)
        end = atan2(corner[1] + by * along - y, corner[0] + bx * along - x)
        turn = (end - begin + pi) % (2 * pi) - pi
        line += [
            (
                x + radius * cos(begin + turn * k / 4000),
                y + radius * sin(begin + turn * k / 4000),
            )
            for k in range(4001)
        ]
    line.append(points[-1])

    found, now = [], 0
    for i in range(STEPS):
        x = 34 * (i + 0.5) / STEPS
        while line[now + 1][0] < x:
            now += 1
        (x0, y0), (x1, y1) = line[now], line[now + 1]
        found.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    return found


def base_height(x):
    """The height of what was there without the wall, with its round inner corner."""
    if x < 16.8765625:
        return 3.855
    if x < 26.8765625:
        round_corner = 12.855 - sqrt(100 - (x - 26.8765625) ** 2)
        return max(WALL_FOOT, min(3.855, round_corner))
    return WALL_FOOT


def wall_in_front():
    """Return how much the wall has in front of FRONT below each height, up to 20.

    There it goes on to the front of the guides, without the room for the tube.
    """
    below, step = [0.0], 20 / 20000
    for i in range(20000):
        z = (i + 0.5) * step
        room = sqrt(max(0, 5.25**2 - (z - 10) ** 2))
        below.append(below[-1] + (min(GUIDE, 8.5 - room) - FRONT) * step)

    def at(z):
        place = min(int(z / step), 19999)
        return below[place] + (z / step - place) * (below[place + 1] - below[place])

    return at


def edge():
    """Return the volume of the edge coupler, by adding up slices of its right half."""

    def outline(inside, outside, foot):
        points = [
            (0, 12.8),
            (10.7 - inside, 12.8),
            (13.7 - inside, 18),
            (27.8 + outside, 18),
            (29.4 + outside, WALL_FOOT),
            (34, WALL_FOOT),
        ]
        return heights(points, (5, 5, 5, foot))

    new, old = outline(3.2, 2, 2.5), outline(0, 0, 5)
    in_front = wall_in_front()
    half, step = 0, 34 / STEPS
    for i in range(STEPS):
        x = (i + 0.5) * step
        aside, base = x - 20, base_height(x)
        high, was = max(new[i], base), max(old[i], base)
        half += (high - was) * (3 + FRONT) * step
        half -= groove_depth(aside) * (high - FLOOR_Z) * step
        if abs(aside) < 6.25:
            half += 3.8 * (was - FLOOR_Z) * step
        else:
            half += (in_front(high) - in_front(base)) * step
    return 14353.7750 + 2 * (half - OLD_GROOVE + finger())


if __name__ == "__main__":
    print(f"corner coupler, volume   {corner():.4f}")
    print(f"edge coupler, volume     {edge():.4f}")
    print(f"test piece, volume       {test_piece():.4f}")
    for name, thickness in (("Small", 0.8), ("Medium and Large", 1)):
        print(f"stretch of the finger    {stretch_of_finger(thickness):.2f} %  {name}")
