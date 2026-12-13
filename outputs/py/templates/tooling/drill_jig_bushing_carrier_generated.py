import cadquery as cq
import math

# --- part_1: Top_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(150.0, 0.0)
wp = wp.lineTo(150.0, 80.0)
wp = wp.lineTo(0.0, 80.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Left_Support_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(15.0, 0.0)
wp = wp.lineTo(15.0, 80.0)
wp = wp.lineTo(0.0, 80.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_3: Right_Support_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(135.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(15.0, 0.0)
wp = wp.lineTo(15.0, 80.0)
wp = wp.lineTo(0.0, 80.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_4: Bushing_Holes_Row1 ---
wp = cq.Workplane('XY').transformed(
    offset=(45.0, 20.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0).extrude(20.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*30.0*i, 0.0*30.0*i, 0.0*30.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_5: Bushing_Holes_Row2 ---
wp = cq.Workplane('XY').transformed(
    offset=(45.0, 60.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0).extrude(20.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*30.0*i, 0.0*30.0*i, 0.0*30.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_6: Locating_Pin_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, 40.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(15.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*90.0*i, 0.0*90.0*i, 0.0*90.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_7: Front_Clamp_Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(30.0, 0.0)
wp = wp.lineTo(30.0, 12.0)
wp = wp.lineTo(0.0, 12.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.cut(wp)

# --- part_8: Rear_Clamp_Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 68.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(30.0, 0.0)
wp = wp.lineTo(30.0, 12.0)
wp = wp.lineTo(0.0, 12.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.cut(wp)

cq.exporters.export(result, 'drill_jig_bushing_carrier.step')