import cadquery as cq
import math

# --- part_1: Piston End Cap ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(4.0)
result = wp

# --- part_2: Piston Cylinder Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(34.0)
result = result.union(wp)

cq.exporters.export(result, 'brake_piston_cylinder.step')