import cadquery as cq
import math

# --- part_1: Head_Block ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-190.0, -72.5)
wp = wp.lineTo(190.0, -72.5)
wp = wp.lineTo(190.0, 72.5)
wp = wp.lineTo(-190.0, 72.5)
wp = wp.lineTo(-190.0, -72.5)
wp = wp.close()
wp = wp.extrude(85.0)
result = wp

cq.exporters.export(result, 'cylinder_head_casting.step')