import cadquery as cq
import math

# --- part_1: Fender_Washer_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.moveTo(0.0, 0.0).circle(5.5)
wp = wp.extrude(1.5)
result = wp

cq.exporters.export(result, 'fender_washer.step')