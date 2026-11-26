import cadquery as cq
import math

# --- part_1: Header Tank Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-200.0, -25.0)
wp = wp.lineTo(200.0, -25.0)
wp = wp.lineTo(200.0, 25.0)
wp = wp.lineTo(-200.0, 25.0)
wp = wp.lineTo(-200.0, -25.0)
wp = wp.close()
wp = wp.moveTo(-197.0, -22.0)
wp = wp.lineTo(197.0, -22.0)
wp = wp.lineTo(197.0, 22.0)
wp = wp.lineTo(-197.0, 22.0)
wp = wp.lineTo(-197.0, -22.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = wp

# --- part_2: Coolant Inlet Neck ---
wp = cq.Workplane('XY').transformed(
    offset=(-160.0, 25.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'radiator_header.step')