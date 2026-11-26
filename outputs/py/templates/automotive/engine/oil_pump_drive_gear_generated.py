import cadquery as cq
import math

# --- part_1: Gear_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(20.0)
result = wp

cq.exporters.export(result, 'oil_pump_drive_gear.step')