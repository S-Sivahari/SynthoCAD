import cadquery as cq
import math

# --- part_1: Button_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.75)
wp = wp.extrude(2.75)
result = wp

# --- part_2: Screw_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'button_head_screw.step')