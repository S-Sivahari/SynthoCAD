import cadquery as cq
import math

# --- part_1: Washer_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.moveTo(0.0, 0.0).circle(5.5)
wp = wp.extrude(2.0)
result = wp

cq.exporters.export(result, 'flat_washer.step')