import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.24)
wp = wp.extrude(7.0)
result = wp

# --- part_2: Threaded_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 7.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(75.0)
result = result.union(wp)

cq.exporters.export(result, 'lag_screw.step')