import cadquery as cq
import math

# --- part_1: Compression Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(1.5)
result = wp

cq.exporters.export(result, 'piston_ring_gap.step')