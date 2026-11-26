import cadquery as cq
import math

# --- part_1: Pulley_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.extrude(22.5)
result = wp

cq.exporters.export(result, 'idler_pulley.step')