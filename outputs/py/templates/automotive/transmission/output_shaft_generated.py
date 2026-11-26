import cadquery as cq
import math

# --- part_1: Shaft_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(340.0)
result = wp

# --- part_2: Spline_Section ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 280.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(55.0)
result = result.union(wp)

# --- part_3: Rear_Bearing_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 260.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'output_shaft.step')