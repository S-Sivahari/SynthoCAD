import cadquery as cq
import math

# --- part_1: Rocker_Arm_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(65.0, 0.0)
wp = wp.lineTo(65.0, 16.0)
wp = wp.lineTo(0.0, 16.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Pivot_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, 8.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'rocker_arm.step')