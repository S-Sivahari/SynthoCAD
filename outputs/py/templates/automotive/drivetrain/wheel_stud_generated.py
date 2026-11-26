import cadquery as cq
import math

# --- part_1: Knurl_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.75)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Thread_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(32.0)
result = result.union(wp)

cq.exporters.export(result, 'wheel_stud.step')