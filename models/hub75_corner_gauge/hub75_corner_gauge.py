"""A gauge for the HUB75 corner coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it on the corner of the display that the left
coupler is for, and look:

    Outside    the two guides around the panel lie against it, without force
    Guides     they go into the bays, and lie against the ribs
    Corners    the round corner of the guide follows that of the bay
    Pin        it goes into its bushing
    Screw      an M3 screw goes in straight; through the slots you see how far it is off

For the other corner, print the mirror image. It is the coupler itself, but thin. See
`coupler_gauge.py`.

---
title: HUB75 corner gauge
source: made here, from `corner_coupler.py`
expected:
  solids: 1
  volume: 1672.4270
  minimum: [-3, -1.6, -30]
  maximum: [22, 4.4, 3]
  reason: >-
    Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.
"""

from cbf import component
from corner_coupler import BUSHING_Z, CornerCoupler
from coupler_gauge import ARM_X, GAUGE, bushing_slots, screw_slots, what_stays
from hub75_panel import EDGE_SCREW_Z, PIN_X, SCREW_X

OUTSIDE = 3  # what stays outside the panel


@component(name="Corner gauge", color="#e8a238")
class CornerGauge(CornerCoupler):
    """The left corner coupler, with slots around the screw and the bushing."""

    def build(self):
        body = super().build() & what_stays(-OUTSIDE, ARM_X, -40, OUTSIDE)
        body = body - screw_slots().at(x=SCREW_X, z=EDGE_SCREW_Z)
        return body - bushing_slots().at(x=PIN_X, z=BUSHING_Z)


model = CornerGauge(**GAUGE)
