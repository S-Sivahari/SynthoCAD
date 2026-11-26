import cadquery as cq
import math

# --- part_1: Center_Block ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-14.0, -14.0)
wp = wp.lineTo(14.0, -14.0)
wp = wp.lineTo(14.0, 14.0)
wp = wp.lineTo(-14.0, 14.0)
wp = wp.lineTo(-14.0, -14.0)
wp = wp.close()
wp = wp.extrude(28.0)
result = wp

# --- part_2: Trunnion_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(14.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.9)
wp = wp.extrude(42.0)
result = result.union(wp)

# --- part_3: Trunnion_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-56.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.9)
wp = wp.extrude(42.0)
result = result.union(wp)

# --- part_4: Trunnion_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 14.0, 0.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.9)
wp = wp.extrude(42.0)
result = result.union(wp)

# --- part_5: Trunnion_4 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -56.0, 0.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.9)
wp = wp.extrude(42.0)
result = result.union(wp)

cq.exporters.export(result, 'u_joint_cross.step')