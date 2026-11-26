import cadquery as cq
import math

# --- part_1: Sun_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Sun_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(34.0)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'planetary_sun_gear.step')