import cadquery as cq
import math

# --- part_1: Sleeve_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(70.0)
result = wp

cq.exporters.export(result, 'rigid_sleeve_coupling.step')