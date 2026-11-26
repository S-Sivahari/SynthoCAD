import cadquery as cq
import math

# --- part_1: Front Arm Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.moveTo(0.0, 0.0).circle(9.5)
wp = wp.extrude(300.0)
result = wp

# --- part_2: Rear Arm Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 120.0, 0.0),
    rotate=(20.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.moveTo(0.0, 0.0).circle(9.5)
wp = wp.extrude(300.0)
result = result.union(wp)

# --- part_3: Ball Joint Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(-15.0, 60.0, 280.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(32.0)
result = result.union(wp)

cq.exporters.export(result, 'control_arm_upper_wishbone.step')