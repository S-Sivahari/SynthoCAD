import cadquery as cq
import math

# --- part_1: Knob Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(22.0)
result = wp

# --- part_2: Female Thread Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.25)
wp = wp.extrude(22.0)
result = result.cut(wp)

cq.exporters.export(result, 'star_knob_female.step')