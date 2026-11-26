import cadquery as cq
import math

# --- part_1: Hollow Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(60.0)
result = wp

cq.exporters.export(result, 'wrist_pin_hollow.step')