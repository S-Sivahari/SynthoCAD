import cadquery as cq
import math

# --- part_1: Cap_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -22.5)
wp = wp.lineTo(40.0, -22.5)
wp = wp.lineTo(40.0, 22.5)
wp = wp.lineTo(-40.0, 22.5)
wp = wp.lineTo(-40.0, -22.5)
wp = wp.close()
wp = wp.extrude(25.0)
result = wp

# --- part_2: Bearing_Bore_Half ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 45.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(31.0)
wp = wp.extrude(15.0)
result = result.cut(wp)

cq.exporters.export(result, 'main_bearing_cap_block.step')