import cadquery as cq
import math

# --- part_1: Horizontal Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -1.5)
wp = wp.lineTo(20.0, -1.5)
wp = wp.lineTo(20.0, 1.5)
wp = wp.lineTo(-20.0, 1.5)
wp = wp.lineTo(-20.0, -1.5)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Vertical Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -20.0)
wp = wp.lineTo(1.5, -20.0)
wp = wp.lineTo(1.5, 20.0)
wp = wp.lineTo(-1.5, 20.0)
wp = wp.lineTo(-1.5, -20.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'inside_corner_bracket.step')