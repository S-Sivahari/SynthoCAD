import cadquery as cq
import math

# --- part_1: O_Ring_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.25)
wp = wp.moveTo(0.0, 0.0).circle(8.75)
wp = wp.extrude(2.5)
result = wp

cq.exporters.export(result, 'o_ring.step')