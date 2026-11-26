import cadquery as cq
import math

# --- part_1: Front_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.extrude(30.0)
result = wp

# --- part_2: Screw_Thread_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(500.0)
result = result.union(wp)

cq.exporters.export(result, 'ball_screw_spindle.step')