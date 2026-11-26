import cadquery as cq
import math

# --- part_1: Mounting_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.extrude(8.0)
result = wp

# --- part_2: Register_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.moveTo(0.0, 0.0).circle(31.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'transmission_case_boss.step')