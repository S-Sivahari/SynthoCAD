import cadquery as cq
import math

# --- part_1: Hex Nut Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-18.0, -18.0)
wp = wp.lineTo(18.0, -18.0)
wp = wp.lineTo(18.0, 18.0)
wp = wp.lineTo(-18.0, 18.0)
wp = wp.lineTo(-18.0, -18.0)
wp = wp.close()
wp = wp.extrude(22.0)
result = wp

# --- part_2: Through Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(22.0)
result = result.cut(wp)

cq.exporters.export(result, 'pipe_union_nut.step')