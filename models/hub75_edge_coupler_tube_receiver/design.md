# Design of the edge coupler with a tube receiver

All sizes are in mm. The numbers come from
[`tube_receiver_calculation.py`](../hub75_coupler_shared/tube_receiver_calculation.py), which you
can run with plain Python. The slide and the click are those of
[the corner coupler](../hub75_corner_coupler_left_tube_receiver/design.md).

## Choices

- **The wall is as high as the guides**, with a round notch for the tube. In CBPF it was a flat wall
  of 3.25 in front of the back.
- **The wall is wider than in CBPF**, 3.2 to the middle and 2 to the end, because its edges have to
  hold the clamp.
- **The clamps are 20 from the middle**, and 16 in Small. There the arm is only 30 long.
- **In Small the foot of the wall is shorter.** Otherwise it sticks out past the round corner of the
  arm.
- **In Large there is a hole for a pin of the panel**, as on
  [the standard one](../hub75_edge_coupler/design.md).

## Volume of Medium

The program adds up slices of the right half. It begins at the coupler of CBPF, 14353.775, which was
calculated from its verification. Then come the wider wall, the grooves with the click, and the wall
in front with the room for the tube. Together that is 15119.208.

The chamfer of 0.5 around the back takes off 30.834, from
[`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py). That leaves **15088.374**.

Small and Large were only compared between SolidCraft and MitCAD.
