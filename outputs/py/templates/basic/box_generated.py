import cadquery as cq
import math

# --- part_1: Box ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(1.0, 0.0)
wp = wp.lineTo(1.0, 1.0)
wp = wp.lineTo(0.0, 1.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(1.0)
result = wp

cq.exporters.export(result, 'box.step')