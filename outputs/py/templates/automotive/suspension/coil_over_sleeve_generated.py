import cadquery as cq
import math

# --- part_1: Spring Collar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(27.0)
wp = wp.extrude(70.0)
result = wp

# --- part_2: Lock Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 58.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.0)
wp = wp.moveTo(0.0, 0.0).circle(27.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'coil_over_sleeve.step')