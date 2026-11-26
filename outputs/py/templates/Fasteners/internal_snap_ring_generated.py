import cadquery as cq
import math

# --- part_1: Circlip_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.75)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(2.0)
result = wp

cq.exporters.export(result, 'internal_snap_ring.step')