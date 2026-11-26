import cadquery as cq
import math

# --- part_1: Horizontal Run ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.85)
wp = wp.moveTo(0.0, 0.0).circle(13.65)
wp = wp.extrude(100.0)
result = wp

# --- part_2: Perpendicular Run ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 50.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.85)
wp = wp.moveTo(0.0, 0.0).circle(13.65)
wp = wp.extrude(100.0)
result = result.union(wp)

cq.exporters.export(result, 'pipe_cross_fitting.step')