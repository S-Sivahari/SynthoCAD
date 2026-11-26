import cadquery as cq
import math

# --- part_1: Liner_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(47.0)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(122.0)
result = wp

# --- part_2: Top_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 122.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(51.0)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'cylinder_liner.step')