import cadquery as cq
import math

# --- part_1: Vertical_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Horizontal_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(15.0)
result = result.union(wp)

# --- part_3: Through_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(15.0)
result = result.cut(wp)

cq.exporters.export(result, 'elbow_fitting.step')