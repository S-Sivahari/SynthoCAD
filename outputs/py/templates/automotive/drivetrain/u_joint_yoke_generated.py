import cadquery as cq
import math

# --- part_1: Tube_Stub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(38.0)
wp = wp.moveTo(0.0, 0.0).circle(34.5)
wp = wp.extrude(40.0)
result = wp

# --- part_2: Yoke_Ear_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(-42.5, 0.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(85.0, 0.0)
wp = wp.lineTo(85.0, 65.0)
wp = wp.lineTo(0.0, 65.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_3: Yoke_Ear_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-42.5, 0.0, 72.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(85.0, 0.0)
wp = wp.lineTo(85.0, 65.0)
wp = wp.lineTo(0.0, 65.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_4: Trunnion_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 44.0, 57.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(85.0)
result = result.cut(wp)

cq.exporters.export(result, 'u_joint_yoke.step')