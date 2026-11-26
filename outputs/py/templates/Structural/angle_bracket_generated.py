import cadquery as cq
import math

# --- part_1: Vertical_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(50.0, 0.0)
wp = wp.lineTo(50.0, 50.0)
wp = wp.lineTo(0.0, 50.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Horizontal_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(50.0, 0.0)
wp = wp.lineTo(50.0, 50.0)
wp = wp.lineTo(0.0, 50.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_3: Mounting_Holes_Vertical ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 10.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

cq.exporters.export(result, 'angle_bracket.step')