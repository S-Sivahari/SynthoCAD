import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.86)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Bolt_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(60.0)
result = result.union(wp)

cq.exporters.export(result, 'hex_bolt_m16.step')