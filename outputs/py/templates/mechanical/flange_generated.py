import cadquery as cq
import math

# --- part_1: extrude_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.extrude(10.0)
result = wp
try:
    result = result.edges('>Z').chamfer(1.5)
except Exception:
    print('WARNING: chamfer of size 1.5 could not be applied and was skipped')

# --- part_2: center_hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5).extrude(10.0)
result = result.cut(wp)

# --- part_3: bolt_holes ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(35.0, 0.0).circle(2.75).extrude(10.0)
pattern_original = wp
for i in range(1, 6):
    angle = 60.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

cq.exporters.export(result, 'flange.step')