"""The volumes of the gauges and the clamp test, calculated without a CAD program.

    pip install shapely
    python models/hub75_coupler_shared/gauge_calculation.py

It draws every height of a gauge as a flat shape, and adds up the areas. The numbers do
not come from the models, so they check the models. It needs shapely, for the areas.
"""

from math import pi, sqrt

from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from tube_receiver_calculation import finger, groove_width

WALL, BASE, GUIDE, RIDGE = 1.2, 1.6, 3, 2
REACH, END = 30, 6  # the end of an arm, and its round corners
RIB_X, RIB_Z = 12.8765625, 10.2409375  # with the fit of 0.25
TOP, BOTTOM = -1.145, -11.1352578125
LEFT = 1.15  # of the panel, on the corner coupler
BAY = 4.740625  # the round corner of a guide
TIP = WALL / 2 - 0.05  # the round ends of the guides
ROUND = 400
# Four places, and how much each counts, to add up a shape that changes evenly.
PLACES = [(0.5 - 0.5 * p, w / 2) for p, w in ((0.8611363, 0.3478548),)]
PLACES += [(0.5 - 0.5 * 0.3399810, 0.6521452 / 2)]
PLACES += [(1 - place, weight) for place, weight in PLACES]


def layers(start, end, area):
    """Add up the areas from one height to another."""
    high = end - start
    return sum(area(start + place * high) * weight for place, weight in PLACES) * high


def round_box(left, bottom, right, top, radius):
    inside = box(left + radius, bottom + radius, right - radius, top - radius)
    return inside.buffer(radius, ROUND)


def disk(x, z, radius):
    return Point(x, z).buffer(radius, ROUND)


def cross(upright, lying, inner):
    """Two round rectangles, with a round corner between them."""
    both = unary_union([upright, lying])
    return both.buffer(inner, ROUND).buffer(-inner, ROUND)


def bay(x, z, to_x, to_z):
    """The bay beside a round corner at (x, z), as far as (to_x, to_z)."""
    left, right = sorted((x, to_x))
    low, high = sorted((z, to_z))
    whole = box(left, low, right, high)
    side_x, side_z = (1 if to_x > x else -1), (1 if to_z > z else -1)
    corner = box(*sorted_box(x, z, x + side_x * BAY, z + side_z * BAY))
    return whole - (corner - disk(x + side_x * BAY, z + side_z * BAY, BAY))


def sorted_box(x0, z0, x1, z1):
    return min(x0, x1), min(z0, z1), max(x0, x1), max(z0, z1)


def slots(x, z, length, turned=False):
    half, thin = length / 2, 0.75
    plus = box(-half, -thin, half, thin).union(box(-thin, -half, thin, half))
    if turned:
        c = sqrt(0.5)
        plus = unary_union(
            [
                Polygon([(c * (a - b), c * (a + b)) for a, b in part])
                for part in (
                    ((-half, -thin), (half, -thin), (half, thin), (-half, thin)),
                    ((-thin, -half), (thin, -half), (thin, half), (-thin, half)),
                )
            ]
        )
    moved = [Polygon([(p + x, q + z) for p, q in plus.exterior.coords])]
    return unary_union(moved)


def volume(outline, bulges, bays, keep, screws, pins, open_to, rooms, seam, extra=None):
    """Add up the base, the guides, the pins and the ridge.

    `open_to(y)` is what the guides around the panel leave free at a height.
    """
    walls = [disk(x, z, 7.45 + WALL) & bushing_side(x, z) for x, z in bulges]
    cut = unary_union(
        [slots(x, z, 8) for x, z in screws]
        + [slots(x, z, 14.9, turned=True) for x, z in pins]
    )
    whole = unary_union([outline, *walls])

    def base(y):
        inset = max(0, -BASE + 0.5 - y)
        shape = whole.buffer(-inset, join_style=2, mitre_limit=99) & keep
        if extra:
            shape = shape | extra
        size = 2.1 if y < -BASE + 0.2 else 1.7 if y < -0.9 else 4.7
        for x, z in screws:
            shape = shape - disk(x, z, size)
        if extra:
            shape = shape - slots(-5, -50, 8) - disk(-5, -50, 1.85)
        return (shape - cut).area

    # The guides: what is outside the ribs, with round ends, and around the bushings.
    guides = outline & bays
    ends = guides.buffer(-TIP, ROUND).buffer(TIP, ROUND)
    near_end = box(-99, -99, 99, -25)
    guides = (guides - near_end) | (ends & near_end)
    guides = unary_union([guides, *walls]) - unary_union(
        [disk(x, z, 7.45) for x, z in rooms]
    )

    def guide(y):
        return ((guides & keep) - open_to(y)).area

    total = sum(
        layers(*part, base)
        for part in (
            (-BASE, -BASE + 0.2),
            (-BASE + 0.2, -BASE + 0.5),
            (-BASE + 0.5, -0.9),
            (-0.9, 0),
        )
    )
    total += layers(0, GUIDE, guide)
    total += len(pins) * pi * (4.7**2 * 2.4 + 1.05**2 * 2)
    return total + seam


def bushing_side(x, z):
    """Where the wall around a bushing is: beside the rib, below 30 degrees up."""
    side = 1 if x > 0 else -1
    radius = 7.45 + WALL
    # The small round end of the wall.
    far, right = radius - TIP, RIB_X + TIP - 8
    down = sqrt(far**2 - right**2)
    longer = radius / far
    tip = disk(side * (RIB_X + TIP), z - down, TIP)
    touch = side * (8 + right * longer), z - down * longer
    high = side * (8 + radius * sqrt(3) / 2), z + radius / 2
    outer = side * 40
    area = Polygon(
        [
            (side * RIB_X, z),
            high,
            (outer, high[1]),
            (outer, touch[1]),
            touch,
            (side * (RIB_X + TIP), z - down),
            (side * RIB_X, z - down),
        ]
    )
    return area | tip


def ridge(bottom, top, y):
    """The ridge at a height. It is a loft of 2.1 high, that begins 0.05 in the base."""
    share = (y + 0.05) / (RIDGE + 0.1)
    foot, end = 2.3, 2.3 - 0.2 * RIDGE
    half = (foot + (end - foot) * share) / 2
    radius = 1 + (end / 2 - 0.01 - 1) * share
    return round_box(-half, bottom, half, top, radius)


def center():
    arm_x, arm_z = RIB_X + WALL, RIB_Z + WALL
    inner = min(10, REACH - arm_x - END - 0.25)
    outline = cross(
        round_box(-arm_x, -REACH, arm_x, REACH, END),
        round_box(-REACH, -arm_z, REACH, arm_z, END),
        inner,
    )
    bays = unary_union(
        [bay(a * RIB_X, b * RIB_Z, a * 40, b * 40) for a in (1, -1) for b in (1, -1)]
    )
    pins = [(-8, 11), (8, -11)]
    keep = box(-22, -20, 22, 20)
    seam = layers(0, RIDGE + 0.05, lambda y: (ridge(-30, 30, y) & keep).area)
    nothing = Polygon()
    screws = [(8, 0), (-8, 0)]
    return volume(outline, [], bays, keep, screws, pins, lambda y: nothing, pins, seam)


def edge():
    arm_x, top, bottom = RIB_X + WALL, TOP + WALL, BOTTOM - WALL
    inner = min(10, REACH - arm_x - END - 0.25)
    end = min(END, (top - bottom) / 2 - 0.01)
    outline = cross(
        round_box(-arm_x, -REACH, arm_x, REACH, end),
        round_box(-REACH, bottom, REACH, top, end),
        inner,
    ) & box(-99, -99, 99, top + 1)
    bays = unary_union(
        [bay(a * RIB_X, BOTTOM, a * 40, -40) for a in (1, -1)] + [box(-99, TOP, 99, 9)]
    )
    pins = [(-8, -19), (8, -19)]

    def beside_guide(y):
        guide = box(-99, TOP + 0.1 * y, 99, 9)
        return (ridge(-REACH, 0, y) - guide).area

    seam = layers(0, RIDGE + 0.05, beside_guide)
    keep, strip = box(-22, -40, 22, 10), box(-11, -58, 1, -27)
    screws = [(-8, -8), (8, -8)]
    lean = lambda y: box(-99, TOP - 1, 99, TOP + 0.1 * y)  # noqa: E731
    return volume(outline, pins, bays, keep, screws, pins, lean, pins, seam, strip)


def corner():
    left, right = LEFT - WALL, RIB_X + WALL
    top, bottom = TOP + WALL, BOTTOM - WALL
    long_arm = REACH - max(right, -bottom)
    short_arm = 19.5 - max(-left, top)
    inner = min(10, min(long_arm, short_arm) - END - 0.25)
    end = min(END, (top - bottom) / 2 - 0.01, (right - left) / 2 - 0.01)
    outline = cross(
        round_box(left, -REACH, right, 19.5, end),
        round_box(-19.5, bottom, REACH, top, end),
        inner,
    )
    bays = unary_union(
        [bay(RIB_X, BOTTOM, 40, -40), box(-99, TOP, 99, 99), box(-99, -99, LEFT, 99)]
    )

    def lean(y):
        side, above = LEFT - 0.1 * y, TOP + 0.1 * y
        return box(side, TOP - 1, 99, above) | box(side, -99, LEFT + 1.25, above)

    keep, pins = box(-3, -40, 22, 3), [(8, -19)]
    # The room for the bushing stops at the wall around the panel.
    room = disk(8, -19, 7.45) & box(LEFT, -99, 99, 99)
    kept = bays - room
    return volume(outline, pins, kept, keep, [(8, -8)], pins, lean, [], 0) - (
        GUIDE * (disk(8, -19, 7.45) & bushing_side(8, -19) & keep).area
    )


def clamp_piece(steps=4000):
    """The piece of the coupler in the test piece for the clamp, in thin layers."""
    arm = round_box(-2.85, -30, 16.8765625, 19.5, END)
    keep = box(7 - 8.75, 0, 7 + 8.75, 30)
    # The back is a little smaller, for the chamfer around it.
    total = layers(-3, -2.5, lambda y: (arm.buffer(2.5 + y, ROUND) & keep).area)
    total += 1.5 * (arm & keep).area
    step = 7 / steps
    for i in range(steps):
        y = -1 + (i + 0.5) * step
        half = groove_width(2.5 - y) if y < 2.3 else 6.25
        cut = box(7 - half, 1.8, 7 + half, 30)
        if 8.5 - y < 5.25:
            high = sqrt(5.25**2 - (8.5 - y) ** 2)
            cut = cut | box(-99, 10 - high, 99, 10 + high)
        total += ((arm & keep) - cut).area * step
    return total + finger()


if __name__ == "__main__":
    for name, make in (
        ("center", center),
        ("edge", edge),
        ("corner", corner),
        ("piece", clamp_piece),
    ):
        print(f"{name:<8}{make():10.3f}")
