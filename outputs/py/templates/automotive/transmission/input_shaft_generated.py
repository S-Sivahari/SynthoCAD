import cadquery as cq
import math

# --- part_1: Clutch_Spline ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Front_Bearing_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_3: Constant_Mesh_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 85.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(27.5)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_4: Rear_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 115.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(205.0)
result = result.union(wp)

cq.exporters.export(result, 'input_shaft.step')