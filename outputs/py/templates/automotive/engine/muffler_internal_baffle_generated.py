import cadquery as cq
import math

# --- part_1: Baffle_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(70.0)
wp = wp.extrude(1.5)
result = wp

# --- part_2: Exhaust_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.extrude(1.5)
result = result.cut(wp)

cq.exporters.export(result, 'muffler_internal_baffle.step')