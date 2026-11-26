import cadquery as cq
import math

# --- part_1: Box_50x30x10 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(50.0, 0.0)
wp = wp.lineTo(50.0, 30.0)
wp = wp.lineTo(0.0, 30.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(0.2)
result = wp

cq.exporters.export(result, 'box_50x30x10.step')