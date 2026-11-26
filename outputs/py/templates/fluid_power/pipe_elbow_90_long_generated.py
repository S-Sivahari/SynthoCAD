import cadquery as cq
import math

# --- part_1: Straight Run ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(26.5)
wp = wp.extrude(90.0)
result = wp

# --- part_2: Cross Run ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 90.0, 90.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(26.5)
wp = wp.extrude(90.0)
result = result.union(wp)

cq.exporters.export(result, 'pipe_elbow_90_long.step')