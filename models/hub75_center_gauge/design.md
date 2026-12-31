# Design of the center gauge

It answers one question: does the [center coupler](../hub75_center_coupler/design.md) fit the panels?
All sizes are in mm. What is said here holds for the other two gauges too: the
[edge](../hub75_edge_gauge/design.md) and the [corner](../hub75_corner_gauge/design.md).

## Choices

- **It is the coupler itself**, with other sizes. So a hole or a round corner that is wrong in the
  coupler is wrong here too. When you change `hub75_panel.py`, both follow.
- **The base is 1.6 thick**, and not less, because the room for the tube around a screw is 0.9 deep.
- **The guides are 3 high and 1.2 thick.** That is enough to feel whether they touch a rib.
- **The arms end 4 past the round corners.** There the guides go on straight.
- **A cross of slots of 1.5** around every screw and bushing shows how far it is off.
- **The room beside the ribs is 0.25**, as in the coupler. That is `fit`.

## When something does not fit

| What you see | What to change in `hub75_panel.py` |
| --- | --- |
| A screw is beside its hole | `SCREW_X`, and `EDGE_SCREW_Z` at the edge and the corner |
| A pin does not go into its bushing | `PIN_X`, `PIN_Z` |
| A guide lies on a rib, or stays away from it | `RIB_X`, `RIB_Z`, `EDGE_RIB_BOTTOM` |
| The round corner of a guide touches the bay | `BAY_RADIUS` |

## Volume

**3119.043**, from [`gauge_calculation.py`](../hub75_coupler_shared/gauge_calculation.py). The coupler in Medium has 17566.559, so this takes less than a fifth.

## Not checked

Nothing was printed.
