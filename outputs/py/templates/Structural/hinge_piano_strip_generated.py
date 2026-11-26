import cadquery as cq
import math

# --- part_1: Fixed Leaf Strip ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-12.5, -300.0)
wp = wp.lineTo(12.5, -300.0)
wp = wp.lineTo(12.5, 300.0)
wp = wp.lineTo(-12.5, 300.0)
wp = wp.lineTo(-12.5, -300.0)
wp = wp.close()
wp = wp.extrude(1.5)
result = wp

# --- part_2: Door Leaf Strip ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-12.5, -300.0)
wp = wp.lineTo(12.5, -300.0)
wp = wp.lineTo(12.5, 300.0)
wp = wp.lineTo(-12.5, 300.0)
wp = wp.lineTo(-12.5, -300.0)
wp = wp.close()
wp = wp.extrude(1.5)
result = result.union(wp)

# --- part_3: Full Length Knuckle Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(21.0, 0.0, 1.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(600.0)
result = result.union(wp)

cq.exporters.export(result, 'hinge_piano_strip.step')