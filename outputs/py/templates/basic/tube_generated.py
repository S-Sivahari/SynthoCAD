import cadquery as cq
import math

# --- part_1: Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(100.0)
result = wp

cq.exporters.export(result, 'tube.step')