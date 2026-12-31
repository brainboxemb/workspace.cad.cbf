"""What is different from CBPF in the couplers, calculated without a CAD program.

    python models/hub75_coupler_shared/coupler_calculation.py

The volume of every coupler begins at the one in the CBPF catalog. This calculates what
was changed here, in mm3. `design.md` beside each coupler adds it up. The sizes are of
Medium, except for the pin of the panel, which only Large reaches.
"""

from math import pi, sqrt

from tube_receiver_calculation import FLOOR_Z, WALL_FOOT, base_height, heights
from tube_receiver_calculation import wall_in_front as wall_up_to

GUIDE = 6  # how far the guides go into the panel
STEPS = 2000


def middles(start, end, steps=STEPS):
    """Return the middle of every step, to add up slices."""
    step = (end - start) / steps
    return [start + (i + 0.5) * step for i in range(steps)]


# --- The corner coupler ---------------------------------------------------------------


def round_ends():
    """Return what the round ends of the four guides take from the corner coupler.

    An arm ends in a corner of 6. A guide of 4 wide begins 2 beside the middle of that
    corner. There its sharp end gets a round corner of 1.5. Two of the guides lean
    outward by 0.1 for every millimeter, so there a part was gone already.
    """
    tip, end = 1.5, 6
    beside = 2 + tip  # the middle of the small round corner
    up = sqrt((end - tip) ** 2 - beside**2)
    touches = beside * end / (end - tip)
    slices = middles(2, touches)
    width = (touches - 2) / STEPS

    def area(start):
        taken = 0
        for x in slices:
            if x > start:
                small = up + sqrt(tip**2 - (x - beside) ** 2)
                taken += (sqrt(end**2 - x**2) - small) * width
        return taken

    layers = middles(0, GUIDE, 200)
    leaning = sum(area(2 + 0.1 * y) for y in layers) * GUIDE / 200
    return 2 * GUIDE * area(2) + 2 * leaning


def wall_beside_bushing():
    """Return what the outer wall keeps, because the room for the bushing stops there.

    The wall begins at X = 1.15 and leans outward. The room is a circle of 7.45 around
    X = 8.
    """
    kept, layers = 0, 400
    for y in middles(0, GUIDE, layers):
        nearest = 8 - 1.15 + 0.1 * y
        if nearest < 7.45:
            step = (7.45 - nearest) / layers
            chords = (sqrt(7.45**2 - x**2) for x in middles(nearest, 7.45, layers))
            kept += 2 * sum(chords) * step * GUIDE / layers
    return kept


# --- The edge coupler with a tube rail ------------------------------------------------


def wall_in_front():
    """Return what the wall has in front of its old front of 3.25, beside the clamps."""
    line = [(0, 12.8), (10.7, 12.8), (13.7, 18), (27.8, 18), (29.4, WALL_FOOT)]
    top = heights([*line, (34, WALL_FOOT)], (5, 5, 5, 5))
    in_front = wall_up_to()
    step, added = 34 / len(top), 0
    for i, high in enumerate(top):
        x = (i + 0.5) * step
        base = base_height(x)
        if abs(x - 20) > 6.25 and high > base:
            added += (in_front(high) - in_front(base)) * step
    return 2 * added


def room_through_guide():
    """Return what the two rooms for a clamp take from the guide in front of them.

    Between X = 13.8 and 26.2 a part above it was open in CBPF already.
    """
    taken = 0
    for x in middles(13.75, 26.25, 20000):
        height = base_height(x)
        taken += (height - FLOOR_Z) * 2.9
        if 13.8 < x < 26.2:
            taken -= max(0, height - 3.55) * 0.6
    return 2 * taken * 12.5 / 20000


# --- The pin of the panel -------------------------------------------------------------


def pin_of_panel(base=4, radius=1.85):
    """Return what the hole for the pin takes from the arm down, in Large.

    The pin is just at the end of the arm, so that takes half of the hole. The edge at
    the back is 0.4 wider and 0.2 high, and at the panel there is a chamfer of 0.4.
    """
    wide = radius + 0.4
    hole = pi * radius**2 * base
    back = pi * (wide**2 - radius**2) * 0.2
    front = pi * 0.4 * (wide**2 + wide * radius + radius**2) / 3
    front -= pi * radius**2 * 0.4
    return (hole + back + front) / 2


def pin_in_chamfer(radius=1.85, chamfer=0.5):
    """Return the part of that hole that the chamfer around the back had taken."""
    shared = 0
    for y in middles(0, chamfer, 400):
        size = radius + 0.4 if y < 0.2 else radius
        deep = chamfer - y
        chords = sum(sqrt(size**2 - z**2) for z in middles(0, deep, 50))
        shared += 2 * chords * deep / 50 * chamfer / 400
    return shared


if __name__ == "__main__":
    print(f"corner, round ends of the guides       - {round_ends():.3f}")
    print(f"corner, wall beside the bushing        + {wall_beside_bushing():.3f}")
    print(f"edge with rail, wall in front          + {wall_in_front():.3f}")
    print(f"edge with rail, room through the guide - {room_through_guide():.3f}")
    print(f"Large, hole for the pin of the panel   - {pin_of_panel():.3f}")
    print(f"Large, of that in the chamfer already    {pin_in_chamfer():.3f}")
