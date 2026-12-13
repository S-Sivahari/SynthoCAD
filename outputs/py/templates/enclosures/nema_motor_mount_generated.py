import cadquery as cq
import math

# --- part_1: Vertical_Face_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(120.0, 0.0)
wp = wp.lineTo(120.0, 120.0)
wp = wp.lineTo(0.0, 120.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Pilot_Register_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 60.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(36.5)
wp = wp.extrude(4.0)
result = result.cut(wp)

# --- part_3: Shaft_Clearance_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 60.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_4: NEMA_Bolt_Holes_Bottom ---
wp = cq.Workplane('XY').transformed(
    offset=(25.21, 0.0, 25.21),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.25).extrude(12.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*69.58*i, 0.0*69.58*i, 0.0*69.58*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_5: NEMA_Bolt_Holes_Top ---
wp = cq.Workplane('XY').transformed(
    offset=(25.21, 0.0, 94.79),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.25).extrude(12.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*69.58*i, 0.0*69.58*i, 0.0*69.58*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_6: Base_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(120.0, 0.0)
wp = wp.lineTo(120.0, 80.0)
wp = wp.lineTo(0.0, 80.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_7: Base_Bolt_Holes_Front ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 15.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*90.0*i, 0.0*90.0*i, 0.0*90.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_8: Base_Bolt_Holes_Rear ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 65.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*90.0*i, 0.0*90.0*i, 0.0*90.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_9: Gusset_Ribs ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 12.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(8.0, 60.0)
wp = wp.lineTo(8.0, 0.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(8.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*72.0*i, 0.0*72.0*i, 0.0*72.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.union(wp)

cq.exporters.export(result, 'nema_motor_mount.step')