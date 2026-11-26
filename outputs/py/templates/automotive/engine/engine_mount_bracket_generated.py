import cadquery as cq
import math

# --- part_1: Base_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(120.0, 0.0)
wp = wp.lineTo(120.0, 60.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

# --- part_2: Vertical_Riser ---
wp = cq.Workplane('XY').transformed(
    offset=(55.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(10.0, 0.0)
wp = wp.lineTo(10.0, 70.0)
wp = wp.lineTo(0.0, 70.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Mount_Through_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 30.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(70.0)
result = result.cut(wp)

cq.exporters.export(result, 'engine_mount_bracket.step')