import cadquery as cq
import math

# --- part_1: Knurled Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Threaded End ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'lug_stud_threaded.step')