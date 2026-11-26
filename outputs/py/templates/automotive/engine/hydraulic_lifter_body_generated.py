import cadquery as cq
import math

# --- part_1: Lifter_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(42.0)
result = wp

cq.exporters.export(result, 'hydraulic_lifter_body.step')