import cadquery as cq
import math

# --- part_1: Dowel_Pin_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(28.0)
result = wp

# --- part_2: Top_Chamfer ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 28.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(0.99)
wp = wp.extrude(1.0)
result = result.union(wp)

# --- part_3: Bottom_Chamfer ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(180.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(0.99)
wp = wp.extrude(1.0)
result = result.union(wp)

cq.exporters.export(result, 'dowel_pin.step')