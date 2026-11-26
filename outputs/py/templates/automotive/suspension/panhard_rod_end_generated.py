import cadquery as cq
import math

# --- part_1: Rod Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(600.0)
result = wp

# --- part_2: Front Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 15.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Rear Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 15.0, 600.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'panhard_rod_end.step')