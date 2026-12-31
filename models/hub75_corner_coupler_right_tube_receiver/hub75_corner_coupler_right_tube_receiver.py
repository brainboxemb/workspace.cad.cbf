"""The HUB75 corner coupler for the right, with a groove for a tube clamp.

It holds the corner of one panel, and hangs on a tube of the frame.
The shape is in `corner_coupler.py` of the left one, and the groove in `tube_clamp.py`.
There is one size, Medium, because the clamp and the tube have one size.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube
    Tube rail       with a rail, on which a loose tube clamp slides
    Tube receiver   with a groove, in which a tube clamp clicks: this model

---
title: HUB75 corner coupler right, tube receiver
source: >-
  `hub75_frame_coupler`, variant Corner right Tube receiver with its rear pattern, in
  the CBPF catalog
expected:
  solids: 1
  volume: 10880.2430
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    By hand, for Medium. The version of before had 11043.5690, which was calculated from
    the verification of the CBPF catalog. Its groove is filled again, 823.744 more, and
    the new groove with the room for the finger takes 1003.421. The nub is 16.320, and a
    line of the ruler of which a slit takes the end 0.032.
"""

from corner_coupler import CornerCoupler

model = CornerCoupler(tube="receiver", right=True)
