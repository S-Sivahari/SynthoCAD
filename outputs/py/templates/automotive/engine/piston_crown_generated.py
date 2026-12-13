import cadquery as cq
import math

# --- part_1: Crown_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(20.0)
result = wp

cq.exporters.export(result, 'piston_crown.step')