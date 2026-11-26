import cadquery as cq
import math

# --- part_1: Tensioner_Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(85.0, 0.0)
wp = wp.lineTo(85.0, 22.0)
wp = wp.lineTo(0.0, 22.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = wp

# --- part_2: Pivot_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(11.0, 11.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(8.0)
result = result.cut(wp)

# --- part_3: Pulley_Mount_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(74.0, 11.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.extrude(8.0)
result = result.cut(wp)

cq.exporters.export(result, 'tensioner_pivot_arm.step')