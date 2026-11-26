import cadquery as cq
import math

# --- part_1: Flange_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(160.0, 0.0)
wp = wp.lineTo(160.0, 50.0)
wp = wp.lineTo(0.0, 50.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = wp

# --- part_2: Runner_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(61.0, 4.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(38.0, 0.0)
wp = wp.lineTo(38.0, 42.0)
wp = wp.lineTo(0.0, 42.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_3: Bolt_Hole_Left ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 25.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.5)
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_4: Bolt_Hole_Right ---
wp = cq.Workplane('XY').transformed(
    offset=(145.0, 25.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.5)
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'intake_manifold_flange.step')