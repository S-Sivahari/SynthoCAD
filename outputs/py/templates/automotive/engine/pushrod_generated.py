import cadquery as cq
import math

# --- part_1: Pushrod_Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.moveTo(0.0, 0.0).circle(2.75)
wp = wp.extrude(310.0)
result = wp

# --- part_2: Ball_End ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(6.0)
result = result.union(wp)

cq.exporters.export(result, 'pushrod.step')