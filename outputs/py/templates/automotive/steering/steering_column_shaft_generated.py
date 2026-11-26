import cadquery as cq
import math

# --- part_1: Column Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.extrude(500.0)
result = wp

# --- part_2: UJ Yoke ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 500.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.extrude(35.0)
result = result.union(wp)

cq.exporters.export(result, 'steering_column_shaft.step')