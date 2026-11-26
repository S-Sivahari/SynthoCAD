import cadquery as cq
import math

# --- part_1: T_Nut_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -5.0)
wp = wp.lineTo(10.0, -5.0)
wp = wp.lineTo(10.0, 5.0)
wp = wp.lineTo(-10.0, 5.0)
wp = wp.lineTo(-10.0, -5.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = wp

# --- part_2: Thread_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(5.0)
result = result.cut(wp)

cq.exporters.export(result, 't_nut.step')