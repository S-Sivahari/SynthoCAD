import cadquery as cq
import math

# --- part_1: Hex_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(8.66, 0.0)
wp = wp.lineTo(8.66, 5.0)
wp = wp.lineTo(4.33, 7.5)
wp = wp.lineTo(-4.33, 7.5)
wp = wp.lineTo(-8.66, 5.0)
wp = wp.lineTo(-8.66, -5.0)
wp = wp.lineTo(-4.33, -7.5)
wp = wp.lineTo(4.33, -7.5)
wp = wp.lineTo(8.66, -5.0)
wp = wp.lineTo(8.66, 0.0)
wp = wp.close()
wp = wp.extrude(6.5)
result = wp

# --- part_2: Bolt_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(50.0)
result = result.union(wp)

cq.exporters.export(result, 'hex_head_bolt.step')