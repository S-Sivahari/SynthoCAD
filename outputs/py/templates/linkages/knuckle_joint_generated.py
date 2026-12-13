import cadquery as cq
import math

# --- part_1: Eye_Rod ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -80.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Eye_Disk ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -7.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(15.0)
result = result.union(wp)

# --- part_3: Eye_Pin_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -7.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(15.0)
result = result.cut(wp)

# --- part_4: Fork_Rod ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(80.0)
result = result.union(wp)

# --- part_5: Fork_Left_Prong ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -20.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_6: Fork_Right_Prong ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_7: Fork_Pin_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -20.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0).extrude(41.0)
result = result.cut(wp)

# --- part_8: Joint_Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_9: Pin_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(5.0)
result = result.union(wp)

cq.exporters.export(result, 'knuckle_joint.step')