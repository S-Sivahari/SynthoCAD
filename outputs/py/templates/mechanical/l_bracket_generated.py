import cadquery as cq
import math

# --- part_1: extrude_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(80.0, 0.0)
wp = wp.lineTo(80.0, 20.0)
wp = wp.lineTo(23.0, 20.0)
wp = wp.threePointArc((20.8787, 20.8787), (20.0, 23.0))
wp = wp.lineTo(20.0, 60.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

cq.exporters.export(result, 'l_bracket.step')