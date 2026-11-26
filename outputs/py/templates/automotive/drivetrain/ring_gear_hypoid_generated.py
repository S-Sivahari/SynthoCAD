import cadquery as cq
import math

# --- part_1: Ring_Gear_Crown ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(105.0)
wp = wp.moveTo(0.0, 0.0).circle(70.0)
wp = wp.extrude(38.0)
result = wp

# --- part_2: Bolt_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(38.0)
result = result.cut(wp)

cq.exporters.export(result, 'ring_gear_hypoid.step')