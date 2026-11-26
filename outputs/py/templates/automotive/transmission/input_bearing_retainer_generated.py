import cadquery as cq
import math

# --- part_1: Retainer_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(70.0)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Bearing_Register_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(16.0)
result = result.union(wp)

cq.exporters.export(result, 'input_bearing_retainer.step')