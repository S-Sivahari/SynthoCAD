import cadquery as cq
import math

# --- part_1: Nut_Base ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.5)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Thread_Hole_M8 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(6.0)
result = result.cut(wp)

# --- part_3: Wings ---
wp = cq.Workplane('XY').transformed(
    offset=(2.0, 2.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(0.0, 10.0)
wp = wp.threePointArc((10.0, 18.0), (24.0, 12.0))
wp = wp.lineTo(6.5, 0.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(4.0)
pattern_original = wp
for i in range(1, 2):
    angle = 180.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.union(wp)

cq.exporters.export(result, 'wing_nut.step')