import cadquery as cq
import math

# --- part_1: Flex_Plate_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(155.0)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Ring_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(161.0)
wp = wp.moveTo(0.0, 0.0).circle(150.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'flex_plate.step')