"""The HUB75 corner coupler for the right, with a rail for a tube clamp.

It holds the corner of one panel, and hangs on a tube of the frame.
The shape is in `corner_coupler.py` of the left one, and the rail in `tube_clamp.py`.
There is one size, Medium, because the clamp and the tube have one size.

There are three kinds of corner coupler, each for the left and the right:

    Standard        with nothing to hold a tube
    Tube rail       with a rail, on which a loose tube clamp slides: this model
    Tube receiver   with a groove, in which a tube clamp clicks

---
title: HUB75 corner coupler right, tube rail
source: >-
  `hub75_frame_coupler`, variant Corner right Tube rail with its rear pattern, in the
  CBPF catalog
expected:
  solids: 1
  volume: 11149.8789
  minimum: [-40, -3, -40]
  maximum: [19.5, 6, 19.5]
  reason: >-
    For Medium, 11214.0091 from the verification of the CBPF catalog, and by hand what
    is different here. As on the standard one, the round ends of the guides take 45.446,
    and the outer wall and the ruler leave 5.691 and 0.129. The smaller end of the rail
    leaves 0.391. The chamfer around the back takes off 24.895, from
    `back_chamfer_calculation.py`.
"""

from corner_coupler import CornerCoupler

model = CornerCoupler(tube="rail", right=True)
