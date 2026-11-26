import cadquery as cq
import math

# --- part_1: HTD_Pulley ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.5)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(23.5)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(2.0)
result = result.union(wp)

cq.exporters.export(result, 'timing_belt_pulley_htd.step')