import cadquery as cq
import math

# --- part_1: Housing_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(120.0)
wp = wp.extrude(220.0)
result = wp

# --- part_2: Main_Cavity ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(100.0)
wp = wp.extrude(100.0)
result = result.cut(wp)

# --- part_3: Pinion_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 110.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(120.0)
result = result.cut(wp)

cq.exporters.export(result, 'differential_housing.step')