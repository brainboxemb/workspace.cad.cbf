"""A gauge for the HUB75 center coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it where four panels meet, and look:

    Guides     they go into the bays without force, and lie against the ribs
    Corners    the round corners of the guides follow those of the bays
    Pins       both go into their bushing
    Screws     an M3 screw goes in straight; through the slots you see how far it is off

It is the coupler itself, but thin. See `coupler_gauge.py`.

---
title: HUB75 center gauge
source: made here, from `center_coupler.py`
expected:
  solids: 1
  volume: 3119.0430
  minimum: [-22, -1.6, -20]
  maximum: [22, 4.4, 20]
  reason: >-
    Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.
"""

from cbf import Axis, Circular, component
from center_coupler import CenterCoupler
from coupler_gauge import (
    ARM_X,
    ARM_Z,
    GAUGE,
    bushing_slots,
    screw_slots,
    what_stays,
)
from hub75_panel import PIN_X, PIN_Z, SCREW_X

TWICE = Circular(2, axis=Axis.Y)


@component(name="Center gauge", color="#e8a238")
class CenterGauge(CenterCoupler):
    """The center coupler, with slots around the screws and the bushings."""

    def build(self):
        body = super().build() & what_stays(-ARM_X, ARM_X, -ARM_Z, ARM_Z)
        body = body - screw_slots().at(x=SCREW_X).pattern(TWICE)
        return body - bushing_slots().at(x=-PIN_X, z=PIN_Z).pattern(TWICE)


model = CenterGauge(**GAUGE, ridge=2)
