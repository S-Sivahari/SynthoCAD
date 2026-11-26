import cadquery as cq
import math

# --- part_1: Gland Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(24.0)
result = wp

# --- part_2: Clamping Nut Hex ---
wp = cq.Workplane('XY').transformed(
    offset=(-11.0, -11.0, 24.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-11.0, -11.0)
wp = wp.lineTo(11.0, -11.0)
wp = wp.lineTo(11.0, 11.0)
wp = wp.lineTo(-11.0, 11.0)
wp = wp.lineTo(-11.0, -11.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Cable Through Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(34.0)
result = result.cut(wp)

cq.exporters.export(result, 'cable_gland_body.step')