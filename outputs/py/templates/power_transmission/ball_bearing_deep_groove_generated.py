import cadquery as cq
import math

# --- part_1: Full_Bearing_Assembly ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(9.0)
result = wp

cq.exporters.export(result, 'ball_bearing_deep_groove.step')