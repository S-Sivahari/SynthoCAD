import cadquery as cq
import math

# --- part_1: Joint Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(30.0)
result = wp

# --- part_2: Threaded Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Ball Socket Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(22.0)
result = result.cut(wp)

cq.exporters.export(result, 'ball_joint_housing.step')