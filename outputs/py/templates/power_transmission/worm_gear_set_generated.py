import cadquery as cq
import math

# --- part_1: Worm_Shaft_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Worm_Thread_Teeth ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, -2.0)
wp = wp.lineTo(5.0, -1.5)
wp = wp.lineTo(5.0, 1.5)
wp = wp.lineTo(0.0, 2.0)
wp = wp.lineTo(0.0, -2.0)
wp = wp.close()
wp = wp.extrude(40.0)
pattern_original = wp
for i in range(1, 10):
    offset = (0.0*6.28*i, 0.0*6.28*i, 1.0*6.28*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.union(wp)

# --- part_3: Worm_Input_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_4: Worm_Wheel_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -60.0, 40.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_5: Worm_Wheel_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -60.0, 40.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.extrude(25.0)
result = result.cut(wp)

# --- part_6: Worm_Wheel_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -60.0, 40.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'worm_gear_set.step')