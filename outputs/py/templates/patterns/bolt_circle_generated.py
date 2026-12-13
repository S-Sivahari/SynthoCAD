import cadquery as cq
import math

# --- part_1: extrude_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-50.0, -50.0)
wp = wp.lineTo(50.0, -50.0)
wp = wp.lineTo(50.0, 50.0)
wp = wp.lineTo(-50.0, 50.0)
wp = wp.lineTo(-50.0, -50.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = wp

# --- part_2: bolt_holes ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(30.0, 0.0).circle(2.75).extrude(10.0)
pattern_original = wp
for i in range(1, 6):
    angle = 60.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

cq.exporters.export(result, 'bolt_circle.step')