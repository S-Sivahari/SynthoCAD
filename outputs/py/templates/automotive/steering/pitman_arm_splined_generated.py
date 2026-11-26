import cadquery as cq
import math

# --- part_1: Arm Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-75.0, -17.5)
wp = wp.lineTo(75.0, -17.5)
wp = wp.lineTo(75.0, 17.5)
wp = wp.lineTo(-75.0, 17.5)
wp = wp.lineTo(-75.0, -17.5)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Splined Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(-16.0, -16.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_3: Drag Link Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(134.0, -17.5, -5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'pitman_arm_splined.step')