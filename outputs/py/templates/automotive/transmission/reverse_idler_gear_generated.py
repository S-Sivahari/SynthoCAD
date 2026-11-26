import cadquery as cq
import math

# --- part_1: Stub_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Idler_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 29.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(36.0)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'reverse_idler_gear.step')