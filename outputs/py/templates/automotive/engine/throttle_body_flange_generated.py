import cadquery as cq
import math

# --- part_1: Flange_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(52.5)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Bolt_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(44.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.5)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'throttle_body_flange.step')