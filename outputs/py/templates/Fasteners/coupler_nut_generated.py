import cadquery as cq
import math

# --- part_1: Coupling_Nut_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(25.0)
result = wp

cq.exporters.export(result, 'coupler_nut.step')