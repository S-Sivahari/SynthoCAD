import cadquery as cq
import math

# --- part_1: Flange_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Housing_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, '2_bolt_flange_bearing.step')