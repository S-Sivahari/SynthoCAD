import cadquery as cq
import math

# --- part_1: Throttle Bore Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(37.5)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Actuator Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 37.5, 30.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(18.0)
result = result.union(wp)

cq.exporters.export(result, 'throttle_body_bore.step')