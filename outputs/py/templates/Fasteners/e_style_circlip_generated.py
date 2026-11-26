import cadquery as cq
import math

# --- part_1: E_Clip ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(1.2)
result = wp

cq.exporters.export(result, 'e_style_circlip.step')