import cadquery as cq
import math

# --- part_1: Hub_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(16.0)
result = wp

# --- part_2: Rear_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(1.0)
result = result.union(wp)

# --- part_3: Pulley_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 17.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_4: Front_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 27.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(1.0)
result = result.union(wp)

# --- part_5: Center_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(30.0)
result = result.cut(wp)

# --- part_6: Teeth ---
wp = cq.Workplane('XY').transformed(
    offset=(7.6, 0.0, 17.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.8, 0.5)
wp = wp.lineTo(0.8, 0.5)
wp = wp.lineTo(0.5, -0.5)
wp = wp.lineTo(-0.5, -0.5)
wp = wp.lineTo(-0.8, 0.5)
wp = wp.close()
wp = wp.extrude(10.0)
pattern_original = wp
for i in range(1, 20):
    angle = 18.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.union(wp)

cq.exporters.export(result, 'timing_pulley.step')