import cadquery as cq
import math

# --- part_1: Square_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-55.0, -55.0)
wp = wp.lineTo(55.0, -55.0)
wp = wp.lineTo(55.0, 55.0)
wp = wp.lineTo(-55.0, 55.0)
wp = wp.lineTo(-55.0, -55.0)
wp = wp.close()
wp = wp.extrude(18.0)
result = wp

# --- part_2: Housing_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(55.0, 55.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, '4_bolt_flange_bearing.step')