# Design of the HUB75 tube clamp

All sizes are in mm. The numbers come from [`calculation.py`](calculation.py), which you can run
with plain Python. Nothing here was measured on a print yet.

## Sizes that you can change

| Parameter | Now | What it does |
| --- | --- | --- |
| `grip` | 0.4 | how much narrower than the tube the ring is printed: the preload |
| `mouth` | 8.5 | the opening through which the tube goes in |
| `wall` | 1.2 | thickness of the ring, three lines of a nozzle of 0.4 |
| `chamfer` | 0.3 | sloped edge around the ring, and around the front of the plate |
| `root` | 0.5 | round corner where an arm stands on the plate |

`on_tube=True` draws the clamp as it sits around the tube, for an assembly. The ring is just as
long, but around a circle of 10. Print it with `on_tube=False`.

## Choices

- **It prints on its side.** The ring and the slide are both 12 wide, so both lie on the bed. The
  layers go around the ring, and it does not split when it bends.
- **A chamfer and not a fillet** at the ends of the ring. One end lies on the bed. There a fillet
  begins almost flat and hangs over, and a chamfer of 45 degrees does not. It also takes away the
  edge that the first layer pushes out, which would scratch the tube.
- **The top and the bottom of the rail have a chamfer too**, of 0.2 around the whole end. So it finds
  the groove, and pushes the nub of the finger aside more easily. It is less than the round corners of
  the rail, which are 0.3.
- **The ends of the mouth are round**, as thick as the ring, so that they slide over the tube.
- **The corner between an arm and the plate is round**, because there the arm bends the most. A larger
  corner makes the arm shorter, so it stretches more. With `root` 0.8 it is 3.1 % and not 2.8 %.
- **The mouth went from 6.2 to 8.5, and the wall from 2 to 1.2.** With the old sizes, those of CBPF,
  the ring stretches about 7 % when it snaps on. PETG does not come back from that.

## Snapping on

Each arm is a bent beam. The tube pushes its end aside by `(10 - mouth) / 2`. How far the plastic
stretches, and the force on one arm:

| `mouth` | wall 1.2 | wall 1.6 | wall 2 |
| --- | --- | --- | --- |
| 7.5 | 3.7 %, 31 N | 5.1 %, 75 N | 6.5 %, 149 N |
| 8 | 3.3 %, 29 N | 4.5 %, 71 N | 5.7 %, 141 N |
| 8.5 | **2.8 %, 27 N** | 3.9 %, 65 N | 5.0 %, 131 N |
| 9 | 2.3 %, 24 N | 3.1 %, 59 N | 4.0 %, 119 N |

The force is for PETG with a stiffness of 2000 N/mm2, and without friction. It is a simple
calculation for small bends, so use it to compare sizes, and a print to decide. The aim is less than
3 %, which is a guess for a printed part that opens now and then.

On the tube a stretch of 0.40 % stays. The ring goes 232 degrees around the tube.

## Volume

| | Calculated |
| --- | --- |
| As printed | 1011.582 |
| On the tube | 993.189 |

It is the outline from the side, times the width of 12. Then come the rail, 16 times its outline of
35.047, and off go the chamfers and the notch for the click. On the tube the ring is as long, but
more of it lies behind the front of the plate. So there the volume is smaller.

## The slide and the click

They belong to the coupler too: see
[the design of the corner coupler](../hub75_corner_coupler_left_tube_receiver/design.md).
