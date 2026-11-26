import cadquery as cq
import math

# --- part_1: Pulley_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Top_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.moveTo(0.0, 0.0).circle(6.4)
wp = wp.extrude(1.5)
result = result.union(wp)

cq.exporters.export(result, 'timing_belt_pulley_gt2.step')