import cadquery as cq
import math

# --- part_1: Bevel_Gear_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(30.0)
result = wp

cq.exporters.export(result, 'straight_bevel_gear.step')