import cadquery as cq
import math

# --- part_1: Hex_Base ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.97)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Castle_Crown ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.5)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(5.0)
result = result.union(wp)

cq.exporters.export(result, 'castle_nut.step')