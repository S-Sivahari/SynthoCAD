import cadquery as cq
import math

# --- part_1: Outer_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(9.0)
result = wp

# --- part_2: Inner_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(9.0)
result = result.union(wp)

cq.exporters.export(result, 'ball_bearing.step')