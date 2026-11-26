import cadquery as cq
import math

# --- part_1: Valve Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(70.0)
result = wp

# --- part_2: Flow Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(60.0)
result = result.cut(wp)

cq.exporters.export(result, 'check_valve_body.step')