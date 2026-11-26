import cadquery as cq
import math

# --- part_1: Gasket Blank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(2.0)
result = wp

cq.exporters.export(result, 'gasket_profile.step')