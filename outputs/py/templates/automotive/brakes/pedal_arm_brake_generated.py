import cadquery as cq
import math

# --- part_1: Pedal Arm Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -140.0)
wp = wp.lineTo(20.0, -140.0)
wp = wp.lineTo(20.0, 140.0)
wp = wp.lineTo(-20.0, 140.0)
wp = wp.lineTo(-20.0, -140.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = wp

# --- part_2: Foot Pad Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, 230.0, -5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -25.0)
wp = wp.lineTo(40.0, -25.0)
wp = wp.lineTo(40.0, 25.0)
wp = wp.lineTo(-40.0, 25.0)
wp = wp.lineTo(-40.0, -25.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = result.union(wp)

cq.exporters.export(result, 'pedal_arm_brake.step')