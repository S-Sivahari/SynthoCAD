import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.04)
wp = wp.extrude(2.8)
result = wp

# --- part_2: Bolt_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 2.8),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.0)
wp = wp.extrude(16.0)
result = result.union(wp)

cq.exporters.export(result, 'hex_bolt_m4.step')