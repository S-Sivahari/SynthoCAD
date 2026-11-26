import cadquery as cq
import math

# --- part_1: Guide_Sleeve ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.moveTo(0.0, 0.0).circle(3.5)
wp = wp.extrude(40.0)
result = wp

cq.exporters.export(result, 'valve_guide_sleeve.step')