import cadquery as cq
import math

# --- part_1: Left_Base_Lip ---
wp = cq.Workplane('XY').transformed(
    offset=(-17.5, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(2.5, 0.0)
wp = wp.lineTo(2.5, 1.0)
wp = wp.lineTo(0.0, 1.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = wp

# --- part_2: Left_Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(-15.0, 1.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(1.0, 0.0)
wp = wp.lineTo(1.0, 5.5)
wp = wp.lineTo(0.0, 5.5)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_3: Top_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(-14.0, 6.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(28.0, 0.0)
wp = wp.lineTo(28.0, 1.0)
wp = wp.lineTo(0.0, 1.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_4: Right_Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(14.0, 1.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(1.0, 0.0)
wp = wp.lineTo(1.0, 5.5)
wp = wp.lineTo(0.0, 5.5)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_5: Right_Base_Lip ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(2.5, 0.0)
wp = wp.lineTo(2.5, 1.0)
wp = wp.lineTo(0.0, 1.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_6: Mounting_Hole_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(-16.0, 0.0, 20.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.5).circle(2.0)
wp = wp.extrude(230.0)
wp = wp.translate((0, 0, -115.0))
result = result.cut(wp)

# --- part_7: Mounting_Hole_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-16.0, 0.0, 50.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-16.0, 0.5).circle(2.0)
wp = wp.extrude(230.0)
wp = wp.translate((0, 0, -115.0))
result = result.cut(wp)

# --- part_8: Mounting_Hole_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(-16.0, 0.0, 80.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-16.0, 0.5).circle(2.0)
wp = wp.extrude(230.0)
wp = wp.translate((0, 0, -115.0))
result = result.cut(wp)

cq.exporters.export(result, 'din_rail.step')