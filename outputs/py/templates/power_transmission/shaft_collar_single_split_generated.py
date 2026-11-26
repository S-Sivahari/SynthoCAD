import cadquery as cq
import math

# --- part_1: Collar_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(16.0)
result = wp

cq.exporters.export(result, 'shaft_collar_single_split.step')