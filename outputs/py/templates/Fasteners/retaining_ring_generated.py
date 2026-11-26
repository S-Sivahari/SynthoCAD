import cadquery as cq
import math

# --- part_1: Retaining_Ring_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(1.0)
result = wp

cq.exporters.export(result, 'retaining_ring.step')