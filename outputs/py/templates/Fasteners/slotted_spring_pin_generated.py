import cadquery as cq
import math

# --- part_1: Spring_Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.moveTo(0.0, 0.0).circle(2.4)
wp = wp.extrude(30.0)
result = wp

cq.exporters.export(result, 'slotted_spring_pin.step')