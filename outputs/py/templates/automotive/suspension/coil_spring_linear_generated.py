import cadquery as cq
import math

# --- part_1: Coil Spring Envelope ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(65.0)
wp = wp.moveTo(0.0, 0.0).circle(58.0)
wp = wp.extrude(320.0)
result = wp

cq.exporters.export(result, 'coil_spring_linear.step')