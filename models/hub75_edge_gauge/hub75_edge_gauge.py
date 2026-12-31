"""A gauge for the HUB75 edge coupler: a small print to check whether it fits.

Print it on its back, as the coupler. Put it at the edge of the display, where two
panels meet, and look:

    Outside    the guide around the edge lies against both panels, without force
    Guides     they go into the bays, and lie against the ribs
    Corners    the round corners of the guides follow those of the bays
    Pins       both go into their bushing
    Screws     an M3 screw goes in straight; through the slots you see how far it is off
    Strip      the pin of the left panel comes through the hole at its end

Only a coupler in Large reaches that last pin. Its place comes from the CBPF catalog,
and was not measured on a panel. The strip shows whether it is right.

The rest is the coupler itself, but thin. See `coupler_gauge.py`.

---
title: HUB75 edge gauge
source: made here, from `edge_coupler.py`
expected:
  solids: 1
  volume: 2964.3810
  minimum: [-22, -1.6, -58]
  maximum: [22, 4.4, 1.055]
  reason: >-
    Calculated in `gauge_calculation.py`, without a CAD program. See `design.md`.
"""

from cbf import Anchor, Axis, Box, Cylinder, component
from coupler_gauge import ARM_X, GAUGE, bushing_slots, screw_slots, what_stays
from edge_coupler import BOTH_PINS, BOTH_SCREWS, BUSHING_Z, EdgeCoupler
from hub75_panel import (
    EDGE_SCREW_Z,
    PANEL_PIN_ROOM,
    PANEL_PIN_X,
    PANEL_PIN_Z,
    PIN_X,
    SCREW_X,
)

STRIP_WIDTH = 12
STRIP_TOP, STRIP_END = -27, -58  # it begins inside the arm down


@component(name="Edge gauge", color="#e8a238")
class EdgeGauge(EdgeCoupler):
    """The edge coupler, with slots, and a strip that goes to the pin of the panel."""

    def build(self):
        body = super().build() & what_stays(-ARM_X, ARM_X, -40, 10)
        body = body + self._strip()
        screw = screw_slots().at(x=-SCREW_X, z=EDGE_SCREW_Z)
        bushing = bushing_slots().at(x=-PIN_X, z=BUSHING_Z)
        body = body - screw.pattern(BOTH_SCREWS) - bushing.pattern(BOTH_PINS)

        hole = Cylinder(
            d=PANEL_PIN_ROOM, h=self.base + 2, axis=Axis.Y, anchor=Anchor.CENTER
        )
        body = body - hole.at(x=PANEL_PIN_X, z=PANEL_PIN_Z)
        return body - screw_slots().at(x=PANEL_PIN_X, z=PANEL_PIN_Z)

    def _strip(self):
        length = STRIP_TOP - STRIP_END
        strip = Box(STRIP_WIDTH, self.base, length, anchor=Anchor.BACK_TOP)
        return strip.at(x=PANEL_PIN_X, z=STRIP_TOP)


model = EdgeGauge(**GAUGE, ridge=2)
