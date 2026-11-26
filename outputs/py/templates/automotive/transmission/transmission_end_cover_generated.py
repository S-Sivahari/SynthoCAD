import cadquery as cq
import math

# --- part_1: Cover_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(90.0)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Bearing_Register_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(28.0)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(15.0)
result = result.union(wp)

cq.exporters.export(result, 'transmission_end_cover.step')