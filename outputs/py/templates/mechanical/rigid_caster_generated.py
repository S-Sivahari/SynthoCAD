import cadquery as cq
import math

# --- part_1: Top_Mounting_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -20.0)
wp = wp.lineTo(20.0, -20.0)
wp = wp.lineTo(20.0, 20.0)
wp = wp.lineTo(-20.0, 20.0)
wp = wp.lineTo(-20.0, -20.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Mounting_Hole_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(15.0, 15.0).circle(2.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

# --- part_3: Mounting_Hole_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, 15.0).circle(2.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

# --- part_4: Mounting_Hole_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(15.0, -15.0).circle(2.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

# --- part_5: Mounting_Hole_4 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -15.0).circle(2.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

# --- part_6: Side_Plate_Left ---
wp = cq.Workplane('XY').transformed(
    offset=(12.0, 10.0, -25.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 28.0)
wp = wp.lineTo(-8.0, 28.0)
wp = wp.lineTo(-8.0, 0.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_7: Side_Plate_Right ---
wp = cq.Workplane('XY').transformed(
    offset=(-15.0, -13.0, -25.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 28.0)
wp = wp.lineTo(-8.0, 28.0)
wp = wp.lineTo(-8.0, 0.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_8: Wheel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -33.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'rigid_caster.step')