import cadquery as cq
import math

# --- part_1: Left_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(-27.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Right_Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(19.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(80.0)
result = result.union(wp)

# --- part_3: U_Bend ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -4.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 27.0).circle(27.0)
wp = wp.moveTo(0.0, 27.0).circle(19.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'u_bolt_round.step')