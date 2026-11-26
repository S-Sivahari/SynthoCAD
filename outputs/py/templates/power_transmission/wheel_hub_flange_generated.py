import cadquery as cq
import math

# --- part_1: Hub_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(37.5)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Wheel_Mounting_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 64.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(70.0)
wp = wp.moveTo(0.0, 0.0).circle(37.5)
wp = wp.extrude(16.0)
result = result.union(wp)

cq.exporters.export(result, 'wheel_hub_flange.step')