import cadquery as cq
import math

# --- part_1: Boss Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Tapped Blind Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(10.0)
result = result.cut(wp)

cq.exporters.export(result, 'mounting_boss.step')