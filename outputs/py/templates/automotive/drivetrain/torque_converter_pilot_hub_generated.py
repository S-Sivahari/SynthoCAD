import cadquery as cq
import math

# --- part_1: Body_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Pilot_Nose ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_3: Bolt_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(29.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(18.0)
result = result.cut(wp)

cq.exporters.export(result, 'torque_converter_pilot_hub.step')