import cadquery as cq
import math

# --- part_1: Spur_Gear_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(20.0)
result = wp

cq.exporters.export(result, 'spur_gear.step')