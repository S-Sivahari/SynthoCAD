import cadquery as cq
import math

# --- part_1: Worm_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(120.0)
result = wp

# --- part_2: Worm_Thread_Zone ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(60.0)
result = result.union(wp)

cq.exporters.export(result, 'worm_screw.step')