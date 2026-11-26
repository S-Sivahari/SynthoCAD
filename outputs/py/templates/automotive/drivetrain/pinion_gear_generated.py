import cadquery as cq
import math

# --- part_1: Pinion_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.extrude(38.0)
result = wp

# --- part_2: Pinion_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 38.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(120.0)
result = result.union(wp)

cq.exporters.export(result, 'pinion_gear.step')