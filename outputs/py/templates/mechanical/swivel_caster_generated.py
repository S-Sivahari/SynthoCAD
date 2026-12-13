import cadquery as cq
import math

# --- part_1: Top_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 68.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -25.0)
wp = wp.lineTo(30.0, -25.0)
wp = wp.lineTo(30.0, 25.0)
wp = wp.lineTo(-30.0, 25.0)
wp = wp.lineTo(-30.0, -25.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Mounting_Holes_Front ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 68.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(20.0, 15.0).circle(3.0)
wp = wp.extrude(3.0)
pattern_original = wp
for i in range(1, 2):
    offset = (-1.0*40.0*i, 0.0*40.0*i, 0.0*40.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_3: Mounting_Holes_Back ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 68.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(20.0, -15.0).circle(3.0)
wp = wp.extrude(3.0)
pattern_original = wp
for i in range(1, 2):
    offset = (-1.0*40.0*i, 0.0*40.0*i, 0.0*40.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_4: Swivel_Race ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 63.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(5.0)
result = result.union(wp)

# --- part_5: Yoke_Base ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(28.0)
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_6: Fork_Left ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 24.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 62.0)
wp = wp.lineTo(-15.0, 62.0)
wp = wp.threePointArc((-25.0, 31.0), (-15.0, 0.0))
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_7: Fork_Right ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, -21.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 62.0)
wp = wp.lineTo(-15.0, 62.0)
wp = wp.threePointArc((-25.0, 31.0), (-15.0, 0.0))
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_8: Wheel_Rim ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 20.0, 15.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(37.5)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_9: Wheel_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 20.0, 15.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_10: Wheel_Spokes ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 7.0, 15.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.5, 7.0)
wp = wp.lineTo(2.5, 7.0)
wp = wp.lineTo(5.0, 31.0)
wp = wp.lineTo(-5.0, 31.0)
wp = wp.lineTo(-2.5, 7.0)
wp = wp.close()
wp = wp.extrude(14.0)
pattern_original = wp
for i in range(1, 3):
    angle = 120.0 * i
    wp = wp.union(pattern_original.rotate((10.0, 0.0, 15.0), (10.0, 1.0, 15.0), angle))
result = result.union(wp)

cq.exporters.export(result, 'swivel_caster.step')