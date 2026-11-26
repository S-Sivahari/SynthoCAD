import cadquery as cq
import math

# --- part_1: A-Arm Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-190.0, -75.0)
wp = wp.lineTo(190.0, -75.0)
wp = wp.lineTo(190.0, 75.0)
wp = wp.lineTo(-190.0, 75.0)
wp = wp.lineTo(-190.0, -75.0)
wp = wp.close()
wp = wp.extrude(15.0)
result = wp

# --- part_2: Ball Joint Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(380.0, 75.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(36.0)
result = result.union(wp)

cq.exporters.export(result, 'control_arm_lower_a_frame.step')