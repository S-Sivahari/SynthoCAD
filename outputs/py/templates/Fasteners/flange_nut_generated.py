import cadquery as cq
import math

# --- part_1: Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(2.5)
result = wp

# --- part_2: Hex_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 2.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'flange_nut.step')