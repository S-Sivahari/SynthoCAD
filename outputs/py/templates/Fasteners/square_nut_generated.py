import cadquery as cq
import math

# --- part_1: Square_Nut_Body ---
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
wp = wp.moveTo(6.5, 6.5).circle(4.0)
wp = wp.extrude(6.5)
result = wp

cq.exporters.export(result, 'square_nut.step')