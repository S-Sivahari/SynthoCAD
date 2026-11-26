import cadquery as cq
import math

# --- part_1: Cap_Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -10.0)
wp = wp.lineTo(10.0, -10.0)
wp = wp.lineTo(10.0, 10.0)
wp = wp.lineTo(-10.0, 10.0)
wp = wp.lineTo(-10.0, -10.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Insert_Plug ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -9.0)
wp = wp.lineTo(9.0, -9.0)
wp = wp.lineTo(9.0, 9.0)
wp = wp.lineTo(-9.0, 9.0)
wp = wp.lineTo(-9.0, -9.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'end_cap.step')