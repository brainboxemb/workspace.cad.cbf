"""A plate with a star knob from the catalog at each end.

Copy this folder to start a model of your own.

---
title: Example
source: made for this workspace
"""

import star_knob
from cbf import Anchor, Box

plate = Box(140, 60, 5, anchor=Anchor.TOP)
knob = star_knob.StarKnob()

model = plate + knob.at(x=-35) + knob.at(x=35)
