import cadquery as cq
import math

# --- part_1: Countersunk_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -3.5))
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(3.5)
result = wp

# --- part_2: Screw_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'flat_head_screw.step')