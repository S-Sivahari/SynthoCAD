import cadquery as cq
import math

# --- part_1: Boss_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(28.0)
result = wp

# --- part_2: Spring_Ball_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(20.0)
result = result.cut(wp)

cq.exporters.export(result, 'detent_spring_ball_boss.step')