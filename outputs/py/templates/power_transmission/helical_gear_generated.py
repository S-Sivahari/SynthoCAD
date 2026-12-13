import cadquery as cq
import math

# --- part_1: Gear_Root_Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Helical_Gear_Teeth ---
wp = cq.Workplane('XY').transformed(
    offset=(17.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, -2.2)
wp = wp.lineTo(5.0, -1.2)
wp = wp.lineTo(5.0, 1.2)
wp = wp.lineTo(0.0, 2.2)
wp = wp.lineTo(0.0, -2.2)
wp = wp.close()
wp = wp.extrude(20.0)
pattern_original = wp
for i in range(1, 20):
    angle = 18.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.union(wp)

# --- part_3: Rear_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_4: Center_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(32.0)
result = result.cut(wp)
try:
    result = result.edges('>Z').chamfer(1.0)
except Exception:
    print('WARNING: chamfer of size 1.0 could not be applied and was skipped')

cq.exporters.export(result, 'helical_gear.step')