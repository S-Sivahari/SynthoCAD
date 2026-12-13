import cadquery as cq
import math

# --- part_1: Collar_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Split_Gap ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, -20.0)
wp = wp.lineTo(1.5, -20.0)
wp = wp.lineTo(1.5, 20.0)
wp = wp.lineTo(0.0, 20.0)
wp = wp.lineTo(0.0, -20.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_3: Mounting_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(12.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -12.0))
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'shaft_collar_split.step')