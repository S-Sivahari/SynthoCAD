import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.62)
wp = wp.extrude(3.5)
result = wp

# --- part_2: Bolt_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'hex_bolt_m5.step')