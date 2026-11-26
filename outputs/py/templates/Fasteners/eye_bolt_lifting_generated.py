import cadquery as cq
import math

# --- part_1: Collar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Threaded_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Lifting_Eye_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -20.0),
    rotate=(0.0, 0.0, 90.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'eye_bolt_lifting.step')