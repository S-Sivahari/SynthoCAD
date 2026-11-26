import cadquery as cq
import math

# --- part_1: Inner_Spline ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(55.0)
result = wp

# --- part_2: Shaft_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 55.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(380.0)
result = result.union(wp)

# --- part_3: Outer_Spline ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 435.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.extrude(50.0)
result = result.union(wp)

cq.exporters.export(result, 'cv_axle_stub_shaft.step')