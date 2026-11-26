import cadquery as cq
import math

# --- part_1: Gear_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.extrude(18.0)
result = wp

cq.exporters.export(result, 'park_pawl_gear.step')