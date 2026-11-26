import cadquery as cq
import math

# --- part_1: Square_Tube_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-12.5, -12.5)
wp = wp.lineTo(12.5, -12.5)
wp = wp.lineTo(12.5, 12.5)
wp = wp.lineTo(-12.5, 12.5)
wp = wp.lineTo(-12.5, -12.5)
wp = wp.close()
wp = wp.moveTo(-10.5, -10.5)
wp = wp.lineTo(10.5, -10.5)
wp = wp.lineTo(10.5, 10.5)
wp = wp.lineTo(-10.5, 10.5)
wp = wp.lineTo(-10.5, -10.5)
wp = wp.close()
wp = wp.extrude(1000.0)
result = wp

cq.exporters.export(result, 'square_tubing.step')