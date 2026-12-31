# Design of the edge gauge

It answers two questions: does the [edge coupler](../hub75_edge_coupler/design.md) fit, and where is the
pin on the back of the left panel? All sizes are in mm. The choices for all gauges, and what to change
when something does not fit, are in [the design of the center gauge](../hub75_center_gauge/design.md).

## The strip

It goes from the arm down to the pin of the panel, 5 beside the seam and 50 below the outside. The hole
is 3.7, as in a coupler in Large, with a cross of slots around it. When the pin is somewhere else, change
`PANEL_PIN_X`, `PANEL_PIN_Z` or `PANEL_PIN_ROOM` in `hub75_panel.py`.

If the pin is far off, it lies against the strip and the gauge does not lie flat. Then cut the strip off,
and measure where the pin is.

## Volume

**2964.381**, from [`gauge_calculation.py`](../hub75_coupler_shared/gauge_calculation.py).

## Not checked

Nothing was printed.
