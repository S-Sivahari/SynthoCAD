import cadquery as cq
import math

# --- part_1: Ratchet Sector ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(5.0)
result = wp

cq.exporters.export(result, 'parking_brake_ratchet.step')