import cadquery as cq
import math

# --- part_1: Wheel Face Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(216.0)
wp = wp.moveTo(0.0, 0.0).circle(34.0)
wp = wp.extrude(8.0)
result = wp

cq.exporters.export(result, 'wheel_spoke_face.step')