import cadquery as cq
import math

# --- part_1: Conical_Spring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(60.0)
result = wp

cq.exporters.export(result, 'compression_spring_conical.step')