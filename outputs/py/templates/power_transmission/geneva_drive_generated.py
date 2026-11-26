import cadquery as cq
import math

# --- part_1: Driver_Disk ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Driver_Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(22.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Driver_Center_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(10.0)
result = result.cut(wp)

# --- part_4: Driven_Disk ---
wp = cq.Workplane('XY').transformed(
    offset=(70.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_5: Geneva_Slots ---
wp = cq.Workplane('XY').transformed(
    offset=(70.0, -3.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(35.0, 0.0)
wp = wp.lineTo(35.0, 7.0)
wp = wp.lineTo(0.0, 7.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(10.0)
pattern_original = wp
for i in range(1, 4):
    angle = 90.0 * i
    wp = wp.union(pattern_original.rotate((70.0, 0.0, 0.0), (70.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_6: Driven_Center_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(70.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(10.0)
result = result.cut(wp)

cq.exporters.export(result, 'geneva_drive.step')