import cadquery as cq
import math

# --- part_1: Pinion Gear Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Clutch Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'starter_pinion_gear.step')