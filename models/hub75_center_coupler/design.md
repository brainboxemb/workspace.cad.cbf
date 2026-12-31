# Design of the center coupler

All sizes are in mm. The shape is that of the center coupler in the CBPF catalog, with a chamfer
around the back.

## Choices

- **It prints on its back.** A chamfer of 0.5 goes around the back, because the first layers come out
  a little wider. A chamfer needs no support there, and a fillet does.
- **The guides are what is left** of a thick cross, after the room for the ribs of the panels is cut
  out. So a guide always follows the ribs, with `fit` between them, now 0.25.
- **The ruler stops 4 before the end of an arm**, so that no line runs over the edge.
- **In Small the base is only 2 thick.** So there the measuring holes are less deep, and a floor of 0.7
  is left.

## Volume of Medium

| | |
| --- | --- |
| The coupler of CBPF, measured | 17601.707 |
| The chamfer around the back, from [`back_chamfer_calculation.py`](../hub75_coupler_shared/back_chamfer_calculation.py) | - 35.148 |
| **Together** | **17566.559** |

Before the chamfer, Small and Large had the volume of CBPF too, without the marks on the back.

## Not checked

Nothing was printed. How tight it sits between the ribs needs a print.
