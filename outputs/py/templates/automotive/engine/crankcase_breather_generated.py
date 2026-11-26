import cadquery as cq
import math

# --- part_1: Breather Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(27.0)
wp = wp.extrude(45.0)
result = wp

# --- part_2: Vent Port ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 30.0, 30.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_3: Baffle Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(2.0)
result = result.union(wp)

cq.exporters.export(result, 'crankcase_breather.step')