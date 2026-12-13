import cadquery as cq
import math

# --- part_1: Nut_Cylinder_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(40.0)
result = wp

# --- part_2: Mounting_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Screw_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(40.0)
result = result.cut(wp)

# --- part_4: Flange_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(22.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.75).extrude(8.0)
pattern_original = wp
for i in range(1, 4):
    angle = 90.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_5: Ball_Return_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(18.0, 0.0, 10.0),
    rotate=(0.0, -90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.0).extrude(18.0)
pattern_original = wp
for i in range(1, 2):
    angle = 180.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 20.0), (0.0, 0.0, 21.0), angle))
result = result.cut(wp)
try:
    result = result.edges('>Z').chamfer(1.5)
except Exception:
    print('WARNING: chamfer of size 1.5 could not be applied and was skipped')

cq.exporters.export(result, 'ball_screw_nut.step')