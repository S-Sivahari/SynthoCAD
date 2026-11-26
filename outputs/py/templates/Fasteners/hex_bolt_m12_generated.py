import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.39)
wp = wp.extrude(7.5)
result = wp

# --- part_2: Bolt_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 7.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(50.0)
result = result.union(wp)

cq.exporters.export(result, 'hex_bolt_m12.step')