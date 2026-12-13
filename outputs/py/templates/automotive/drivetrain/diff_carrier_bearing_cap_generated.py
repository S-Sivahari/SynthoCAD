import cadquery as cq
import math

# --- part_1: Cap_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(80.0, 0.0)
wp = wp.threePointArc((88.5412, 27.5), (80.0, 55.0))
wp = wp.lineTo(0.0, 55.0)
wp = wp.threePointArc((-8.5412, 27.5), (0.0, 0.0))
wp = wp.close()
wp = wp.extrude(28.0)
result = wp

# --- part_2: Bearing_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.extrude(28.0)
result = result.cut(wp)

# --- part_3: Bolt_Hole_L ---
wp = cq.Workplane('XY').transformed(
    offset=(12.5, 45.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(28.0)
result = result.cut(wp)

# --- part_4: Bolt_Hole_R ---
wp = cq.Workplane('XY').transformed(
    offset=(67.5, 45.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(28.0)
result = result.cut(wp)

cq.exporters.export(result, 'diff_carrier_bearing_cap.step')