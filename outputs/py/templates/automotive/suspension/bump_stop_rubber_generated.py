import cadquery as cq
import math

# --- part_1: Rubber Cone Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Mounting Stud ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'bump_stop_rubber.step')