import cadquery as cq
import math

# --- part_1: Axle Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.extrude(800.0)
result = wp

# --- part_2: Left Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_3: Right Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 788.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'axle_housing_tube.step')