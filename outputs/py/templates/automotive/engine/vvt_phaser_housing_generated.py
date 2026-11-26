import cadquery as cq
import math

# --- part_1: Phaser_Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(35.0)
result = wp

# --- part_2: Sprocket_Rim ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.extrude(5.0)
result = result.union(wp)

cq.exporters.export(result, 'vvt_phaser_housing.step')