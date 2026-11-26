import cadquery as cq
import math

# --- part_1: Spring Blade ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-600.0, -32.5)
wp = wp.lineTo(600.0, -32.5)
wp = wp.lineTo(600.0, 32.5)
wp = wp.lineTo(-600.0, 32.5)
wp = wp.lineTo(-600.0, -32.5)
wp = wp.close()
wp = wp.extrude(9.0)
result = wp

# --- part_2: Front Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 32.5, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(65.0)
result = result.union(wp)

# --- part_3: Rear Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(1200.0, 32.5, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(65.0)
result = result.union(wp)

cq.exporters.export(result, 'leaf_spring_master.step')