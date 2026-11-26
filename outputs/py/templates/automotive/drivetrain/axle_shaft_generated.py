import cadquery as cq
import math

# --- part_1: Shaft_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(540.0)
result = wp

# --- part_2: Wheel_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 540.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(65.0)
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Spline_Section ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.0)
wp = wp.extrude(60.0)
result = result.union(wp)

cq.exporters.export(result, 'axle_shaft.step')