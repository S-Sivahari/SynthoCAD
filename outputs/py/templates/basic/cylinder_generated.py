import cadquery as cq
import math

# --- part_1: Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.5, 0.5).circle(0.5)
wp = wp.extrude(1.0)
result = wp

cq.exporters.export(result, 'cylinder.step')