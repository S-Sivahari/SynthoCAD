import cadquery as cq
import math

# --- part_1: Web Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -0.75)
wp = wp.lineTo(30.0, -0.75)
wp = wp.lineTo(30.0, 0.75)
wp = wp.lineTo(-30.0, 0.75)
wp = wp.lineTo(-30.0, -0.75)
wp = wp.close()
wp = wp.extrude(900.0)
result = wp

# --- part_2: Rear Weld Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -0.75)
wp = wp.lineTo(9.0, -0.75)
wp = wp.lineTo(9.0, 0.75)
wp = wp.lineTo(-9.0, 0.75)
wp = wp.lineTo(-9.0, -0.75)
wp = wp.close()
wp = wp.extrude(900.0)
result = result.union(wp)

# --- part_3: Front Weld Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(-18.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -0.75)
wp = wp.lineTo(9.0, -0.75)
wp = wp.lineTo(9.0, 0.75)
wp = wp.lineTo(-9.0, 0.75)
wp = wp.lineTo(-9.0, -0.75)
wp = wp.close()
wp = wp.extrude(900.0)
result = result.union(wp)

cq.exporters.export(result, 'a_pillar_inner.step')