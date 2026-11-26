import cadquery as cq
import math

# --- part_1: Fixed Leaf ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -37.5)
wp = wp.lineTo(20.0, -37.5)
wp = wp.lineTo(20.0, 37.5)
wp = wp.lineTo(-20.0, 37.5)
wp = wp.lineTo(-20.0, -37.5)
wp = wp.close()
wp = wp.extrude(2.5)
result = wp

# --- part_2: Door Leaf ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -37.5)
wp = wp.lineTo(20.0, -37.5)
wp = wp.lineTo(20.0, 37.5)
wp = wp.lineTo(-20.0, 37.5)
wp = wp.lineTo(-20.0, -37.5)
wp = wp.close()
wp = wp.extrude(2.5)
result = result.union(wp)

# --- part_3: Knuckle Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(35.0, 0.0, 2.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(75.0)
result = result.union(wp)

cq.exporters.export(result, 'hinge_butt_leaf.step')