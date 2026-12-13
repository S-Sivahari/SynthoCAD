import cadquery as cq
import math

# --- part_1: Bell_Housing_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(15.0, 0.0)
wp = wp.lineTo(40.0, 0.0)
wp = wp.lineTo(40.0, 10.0)
wp = wp.threePointArc((44.6223, 32.9748), (35.0, 55.0))
wp = wp.lineTo(20.0, 65.0)
wp = wp.lineTo(15.0, 65.0)
wp = wp.lineTo(15.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = wp

# --- part_2: Bolt_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(47.5)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Flange_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(41.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(8.0)
pattern_original = wp
for i in range(1, 6):
    angle = 60.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

cq.exporters.export(result, 'cv_joint_housing.step')