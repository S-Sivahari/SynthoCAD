import cadquery as cq
import math

# --- part_1: extrude_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(160.0, 0.0)
wp = wp.lineTo(160.0, 40.0)
wp = wp.lineTo(0.0, 40.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = wp

# --- part_2: cut_slots ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(15.0, 15.0)
wp = wp.lineTo(25.0, 15.0)
wp = wp.lineTo(25.0, 25.0)
wp = wp.lineTo(15.0, 25.0)
wp = wp.lineTo(15.0, 15.0)
wp = wp.close()
wp = wp.extrude(5.0)
pattern_original = wp
for i in range(1, 8):
    offset = (1.0*20.0*i, 0.0*20.0*i, 0.0*20.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

cq.exporters.export(result, 'linear_array.step')