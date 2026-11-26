import cadquery as cq
import math

# --- part_1: Cylinder_10x20 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(10.0, 10.0).circle(10.0)
wp = wp.extrude(1.0)
result = wp

cq.exporters.export(result, 'cylinder_10x20.step')