# Design of the test piece for the slide

It answers one question: how much room does the slide need on your printer? All sizes are in mm.

- Five grooves with 0.10 to 0.30 of room at every wall. The number of dots says which one it is.
- The grooves lie as in a coupler, and the rail lies on its side as the clamp does. A printer is not
  equally exact in every direction, so this matters.
- Take the first groove in which the rail slides by hand without play, and put its number in
  `CLEARANCE` in `tube_clamp.py`. The couplers follow, and the clamp stays as it is.

## Volume

Block: 12 x (84 x 6 - the outlines of the five grooves) - 15 dots of 1.2 wide and 0.5 deep. Rail: 20
long, with the outline of the rail of the clamp and a plate of 12 x 4 with two chamfers of 0.2. The
chamfers around both ends of the rail take off 0.846. Together **5482.805**, from
[`tube_receiver_calculation.py`](../hub75_coupler_shared/tube_receiver_calculation.py).
