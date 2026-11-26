import cadquery as cq
import math

# --- part_1: Spline_Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.moveTo(0.0, 0.0).circle(17.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Yoke_Ear_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(-41.0, 0.0, 80.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(82.0, 0.0)
wp = wp.lineTo(82.0, 60.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'slip_yoke.step')