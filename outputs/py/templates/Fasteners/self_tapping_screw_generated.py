import cadquery as cq
import math

# --- part_1: Pan_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(3.0)
result = wp

# --- part_2: Thread_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'self_tapping_screw.step')