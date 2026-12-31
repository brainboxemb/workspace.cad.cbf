# Design of the test piece for the clamp

It answers three questions: does the clamp slide, does it click, and does it hold the tube? All sizes are
in mm.

- **Print [the five grooves](../hub75_slide_test/design.md) first.** They tell how much room the slide
  needs. This piece has the room of the couplers, `CLEARANCE` in `tube_clamp.py`.
- **The piece is cut out of the real corner coupler**, in Medium, so it has the same groove, finger and
  notch. The clamp is the real one.
- **2.5 of the coupler stays** at both sides of the room for the clamp. In the coupler there is more, so
  the piece bends a little easier.
- **They lie as they print**: the piece on its back, and the clamp on its side.

| What you see | What to change |
| --- | --- |
| The clamp slides too tight, or has play | `CLEARANCE` in `tube_clamp.py` |
| It does not click, or the finger breaks | the finger in `tube_clamp.py` |
| The tube is loose, or turns too hard | `grip` of the clamp |
| The tube goes in too hard, or falls out | `mouth` and `wall` of the clamp |

## Volume

| | |
| --- | --- |
| The piece of the coupler, from [`gauge_calculation.py`](../hub75_coupler_shared/gauge_calculation.py) | 1329.562 |
| [The clamp](../hub75_tube_clamp/design.md) | 1011.582 |
| **Together** | **2341.144** |

## Not checked

Nothing was printed.
