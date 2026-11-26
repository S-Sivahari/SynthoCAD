import cadquery as cq
import math

# --- part_1: Key ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -4.0)
wp = wp.lineTo(4.0, -4.0)
wp = wp.lineTo(4.0, 4.0)
wp = wp.lineTo(-4.0, 4.0)
wp = wp.lineTo(-4.0, -4.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = wp

cq.exporters.export(result, 'parallel_key_square.step')