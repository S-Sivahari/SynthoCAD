import cadquery as cq
import math

# --- part_1: Main_Shaft_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.5)
wp = wp.extrude(120.0)
result = wp

# --- part_2: Spline_Teeth ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(9.0, -2.5)
wp = wp.lineTo(12.5, -2.5)
wp = wp.lineTo(12.5, 2.5)
wp = wp.lineTo(9.0, 2.5)
wp = wp.lineTo(9.0, -2.5)
wp = wp.close()
wp = wp.extrude(40.0)
pattern_original = wp
for i in range(1, 8):
    angle = 45.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 1.0, 0.0), angle))
result = result.union(wp)

# --- part_3: Shaft_Center_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(2.0)
result = result.cut(wp)
try:
    result = result.edges().chamfer(0.5)
except Exception:
    print('WARNING: chamfer of size 0.5 could not be applied and was skipped')

cq.exporters.export(result, 'spline_shaft.step')