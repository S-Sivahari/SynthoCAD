import cadquery as cq
import math

# --- part_1: Throttle Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -100.0)
wp = wp.lineTo(15.0, -100.0)
wp = wp.lineTo(15.0, 100.0)
wp = wp.lineTo(-15.0, 100.0)
wp = wp.lineTo(-15.0, -100.0)
wp = wp.close()
wp = wp.extrude(6.0)
result = wp

# --- part_2: Foot Pad Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 80.0, -3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -20.0)
wp = wp.lineTo(30.0, -20.0)
wp = wp.lineTo(30.0, 20.0)
wp = wp.lineTo(-30.0, 20.0)
wp = wp.lineTo(-30.0, -20.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'pedal_arm_throttle.step')