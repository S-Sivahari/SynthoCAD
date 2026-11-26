import cadquery as cq
import math

# --- part_1: Sleeve_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.moveTo(0.0, 0.0).circle(37.0)
wp = wp.extrude(22.0)
result = wp

# --- part_2: Fork_Groove_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.extrude(6.0)
result = result.union(wp)

cq.exporters.export(result, 'synchro_sleeve.step')