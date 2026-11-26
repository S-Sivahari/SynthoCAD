import cadquery as cq
import math

# --- part_1: Cylinder Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(400.0)
result = wp

# --- part_2: Port Boss A ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 50.0, 40.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_3: Port Boss B ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 50.0, 360.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'hydraulic_cylinder_barrel.step')