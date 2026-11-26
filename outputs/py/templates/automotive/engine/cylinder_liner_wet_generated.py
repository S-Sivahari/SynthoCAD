import cadquery as cq
import math

# --- part_1: Liner Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(48.0)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(140.0)
result = wp

# --- part_2: Top Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 140.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'cylinder_liner_wet.step')