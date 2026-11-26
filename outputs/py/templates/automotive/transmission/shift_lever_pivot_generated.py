import cadquery as cq
import math

# --- part_1: Mount_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-27.5, -15.0)
wp = wp.lineTo(27.5, -15.0)
wp = wp.lineTo(27.5, 15.0)
wp = wp.lineTo(-27.5, 15.0)
wp = wp.lineTo(-27.5, -15.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

# --- part_2: Pivot_Block_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(12.5, 5.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -10.0)
wp = wp.lineTo(15.0, -10.0)
wp = wp.lineTo(15.0, 10.0)
wp = wp.lineTo(-15.0, 10.0)
wp = wp.lineTo(-15.0, -10.0)
wp = wp.close()
wp = wp.extrude(35.0)
result = result.union(wp)

# --- part_3: Pivot_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(27.5, 25.0, 27.5),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

cq.exporters.export(result, 'shift_lever_pivot.step')