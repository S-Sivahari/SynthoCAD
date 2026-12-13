import cadquery as cq
import math

# --- part_1: Set_Screw_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Hex_Socket ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -5.0))
wp = wp.moveTo(2.0, 0.0)
wp = wp.lineTo(2.0, 1.155)
wp = wp.lineTo(1.0, 1.732)
wp = wp.lineTo(-1.0, 1.732)
wp = wp.lineTo(-2.0, 1.155)
wp = wp.lineTo(-2.0, -1.155)
wp = wp.lineTo(-1.0, -1.732)
wp = wp.lineTo(1.0, -1.732)
wp = wp.lineTo(2.0, -1.155)
wp = wp.lineTo(2.0, 0.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = result.cut(wp)

cq.exporters.export(result, 'set_screw.step')