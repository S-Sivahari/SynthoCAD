import cadquery as cq
import math

# --- part_1: Square_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-6.5, -6.5)
wp = wp.lineTo(6.5, -6.5)
wp = wp.lineTo(6.5, 6.5)
wp = wp.lineTo(-6.5, 6.5)
wp = wp.lineTo(-6.5, -6.5)
wp = wp.close()
wp = wp.extrude(6.0)
result = wp

# --- part_2: Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(35.0)
result = result.union(wp)

cq.exporters.export(result, 'square_head_bolt.step')