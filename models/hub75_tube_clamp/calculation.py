"""The calculations behind the tube clamp. They need no CAD program and no CBF.

    python models/hub75_tube_clamp/calculation.py

What they mean is in `design.md`. The volume does not come from the model, so it checks
the model. When you change a size in the model, change it here too.
"""

from math import acos, asin, atan2, cos, degrees, pi, sin, sqrt, tan

TUBE = 10
WIDTH = 12  # of the clamp, along the tube
HEIGHT = 16  # of the slide
PLATE = 1  # thickness of the plate behind the ring
PLATE_CHAMFER = 0.2  # beside the edges of the coupler
RAIL_CHAMFER = 0.2  # around both ends of the rail
PLATE_FRONT = -5  # where the ring begins, seen from the middle of the tube
STIFFNESS = 2000  # of PETG, in N/mm2; a print is often a little weaker


def ring_sizes(grip, mouth, wall, on_tube=False):
    """Return the radius inside, and the angle from the front to a round end."""
    inside = (TUBE - grip) / 2
    middle = inside + wall / 2
    angle = asin((mouth + wall) / 2 / middle)
    if on_tube:  # just as long, around a wider circle
        inside = TUBE / 2
        angle = pi - (pi - angle) * middle / (inside + wall / 2)
    return inside, angle


def volume(grip=0.4, mouth=8.5, wall=1.2, chamfer=0.3, root=0.5, on_tube=False):
    """Return the volume: the outline seen from the side, times the width.

    Then the chamfers go off. A chamfer is a small triangle that goes along the outline.
    On a round part its length is that of the circle through its center of gravity.
    """
    inside, end = ring_sizes(grip, mouth, wall, on_tube)
    outside = inside + wall
    plate = -PLATE_FRONT  # from the middle of the tube

    # Two arms with their round ends, without what lies behind the front of the plate.
    ring = (pi - end) * (outside**2 - inside**2) + pi * wall**2 / 4
    ring -= outside**2 * acos(plate / outside) - plate * sqrt(outside**2 - plate**2)

    # The round corner between an arm and the plate. Its middle is at (back, up).
    back = plate - root
    up = sqrt((outside + root) ** 2 - back**2)
    touch = asin(up / (outside + root))  # where it touches the arm, from the back
    meet = sqrt(outside**2 - plate**2)  # where the arm would meet the plate
    corner = (plate * (up - meet) + root * up) / 2
    corner -= outside**2 * (touch - acos(plate / outside)) / 2
    corner -= root**2 * (pi - touch) / 2

    along = (
        2 * (pi - end) * (inside + chamfer / 3)
        + 2 * (pi - touch - end) * (outside - chamfer / 3)
        + 2 * pi * (wall / 2 - chamfer / 3)
        + 2 * (pi - touch) * (root + chamfer / 3)
        + 2 * (HEIGHT / 2 - up)
    )
    chamfers = 2 * along * chamfer**2 / 2 + 2 * HEIGHT * PLATE_CHAMFER**2 / 2

    # The top and the bottom of the plate. In its four corners two chamfers cross.
    chamfers += 2 * WIDTH * chamfer**2 / 2 - 4 * chamfer**3 / 3
    chamfers += rail_ends()

    # The outline of the rail: a rectangle, without the neck and the slope at both
    # sides, and with round corners of 0.3. There are two inner and two outer corners
    # of 45 degrees, and two square ones.
    turn = tan(pi / 8)
    round_corners = 2 * (turn - pi / 8) * (0.25 - 0.09)
    rail = WIDTH * 3.3 - 2 * (1.2 * 1.3 + 0.72) + round_corners
    notch = 6.8 * 0.8 * 3.2  # what the nub of the finger needs in the rail
    front = WIDTH * (ring + 2 * corner + PLATE * HEIGHT)
    return front - chamfers + rail * HEIGHT - notch


def rail_ends(chamfer=RAIL_CHAMFER):
    """Return what the chamfers around both ends of the rail take away.

    They go along the outline, from the middle of the wide side to the plate.
    """
    turn = tan(pi / 8)  # a round corner of 45 degrees takes this much of both sides
    straight = (
        (WIDTH / 2 - 0.3)  # half the wide side
        + (0.8 - 0.3 - 0.3 * turn)  # the lip
        + (1.2 * sqrt(2) - 0.3 * turn - 0.5 * turn)  # the slope
        + (1.3 - 0.5 * turn - 0.3)  # the neck
        + (1.2 - 0.3 - PLATE_CHAMFER)  # the back of the plate
    )
    outer = (pi / 2 + pi / 4) * (0.3 - chamfer / 3)
    inner = pi / 4 * (0.5 + chamfer / 3) + pi / 2 * (0.3 + chamfer / 3)
    # The last term is the end, against the chamfer of the plate.
    half_end = (straight + outer + inner) * chamfer**2 / 2 + chamfer**3 / 6
    return 4 * half_end


def snap(grip=0.4, mouth=8.5, wall=1.2, root=0.5, steps=6000):
    """Return the stretch in % and the force in N on one arm, when the tube goes in.

    An arm is a bent beam. The tube pushes its end aside until the mouth is as wide as
    the tube. Where the round corner begins, the arm gets thicker, up to the plate.
    There it is fixed.
    """
    inside, end = ring_sizes(grip, mouth, wall)
    middle, far = inside + wall / 2, inside + wall + root
    back = -PLATE_FRONT - root  # the middle of the round corner is at (back, up)
    up = sqrt(far**2 - back**2)
    corner = atan2(up, back)  # from the back, here the round corner begins
    step = (pi - atan2(up, -PLATE_FRONT) - end) / steps
    bend = most = 0
    for i in range(steps):
        angle = end + (i + 0.5) * step
        from_back = pi - angle
        thick = wall
        if from_back < corner:
            along = back * cos(from_back) + up * sin(from_back)
            thick = along - sqrt(max(0, root**2 - far**2 + along**2)) - inside
        arm = cos(end) - cos(angle)
        bend += arm**2 / thick**3 * step
        most = max(most, arm / thick**2)
    aside = (TUBE - mouth) / 2
    force = aside * STIFFNESS * WIDTH / 12 / (middle**3 * bend)
    return 100 * force * middle * most * 6 / (WIDTH * STIFFNESS), force


def stretch_on_tube(grip=0.4, wall=1.2):
    """Return the stretch in % that stays while the clamp sits on the tube."""
    middle = (TUBE + wall) / 2
    return 100 * wall / 2 * (1 / (middle - grip / 2) - 1 / middle)


if __name__ == "__main__":
    print(f"volume, as printed    {volume():.4f}")
    print(f"volume, on the tube   {volume(on_tube=True):.4f}")
    print(
        f"around the tube       {360 - 2 * degrees(ring_sizes(0.4, 8.5, 1.2)[1]):.0f}"
    )
    print(f"stretch on the tube   {stretch_on_tube():.2f} %")
    print("wall  mouth  stretch  force on an arm")
    for wall in (1.2, 1.6, 2):
        for mouth in (7.5, 8, 8.5, 9):
            stretch, force = snap(mouth=mouth, wall=wall)
            print(f"{wall:<4}  {mouth:<5}  {stretch:.1f} %    {force:.0f} N")
