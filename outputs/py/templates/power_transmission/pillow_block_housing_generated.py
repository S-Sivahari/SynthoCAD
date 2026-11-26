import cadquery as cq
import math

# --- part_1: Base_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-60.0, -20.0)
wp = wp.lineTo(60.0, -20.0)
wp = wp.lineTo(60.0, 20.0)
wp = wp.lineTo(-60.0, 20.0)
wp = wp.lineTo(-60.0, -20.0)
wp = wp.close()
wp = wp.extrude(15.0)
result = wp

# --- part_2: Bearing_Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 10.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(40.0)
result = result.union(wp)

cq.exporters.export(result, 'pillow_block_housing.step')