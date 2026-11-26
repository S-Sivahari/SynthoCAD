import cadquery as cq
import math

# --- part_1: Shaft_Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(38.0)
wp = wp.moveTo(0.0, 0.0).circle(34.5)
wp = wp.extrude(1200.0)
result = wp

cq.exporters.export(result, 'driveshaft_tube.step')