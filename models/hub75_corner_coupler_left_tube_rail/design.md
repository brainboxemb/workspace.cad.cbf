# Design of the corner coupler with a tube rail

All sizes are in mm. The numbers come from
[`coupler_calculation.py`](../hub75_coupler_shared/coupler_calculation.py), which you can run
with plain Python. What it has in common with the standard one is in
[the design of the corner coupler](../hub75_corner_coupler_left/design.md). The rail is that of the
[edge coupler](../hub75_edge_coupler_tube_rail/design.md), and so are the choices for it.

## Volume

| | |
| --- | --- |
| The coupler of CBPF, from its verification | 11214.009 |
| The round ends of the guides | - 45.446 |
| The outer wall beside the bushing | + 5.691 |
| The lines on the very end of the arms, which are not here | + 0.129 |
| The smaller end of the rail | + 0.391 |
| The chamfer around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 24.895 |
| **Together** | **11149.879** |

The two small numbers, 0.129 and 0.391, were calculated by hand when that was changed. They are not in
the program.

## Not checked

Nothing was printed.
