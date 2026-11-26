import cadquery as cq
import math

# --- part_1: Gear_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'differential_spider_gear.step')