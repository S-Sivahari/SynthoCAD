import cadquery as cq
import math

# --- part_1: Cylinder Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.moveTo(0.0, 0.0).circle(8.5)
wp = wp.extrude(250.0)
result = wp

# --- part_2: Chrome Rod ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 250.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(200.0)
result = result.union(wp)

# --- part_3: Upper End Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 450.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(16.0)
result = result.union(wp)

# --- part_4: Lower End Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(16.0)
result = result.union(wp)

cq.exporters.export(result, 'gas_spring_body.step')