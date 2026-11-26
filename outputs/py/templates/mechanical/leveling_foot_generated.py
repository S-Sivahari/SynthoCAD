import cadquery as cq
import math

# --- part_1: Threaded_Stem ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(50.0)
result = wp

# --- part_2: Foot_Pad ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'leveling_foot.step')