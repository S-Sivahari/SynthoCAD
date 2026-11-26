import cadquery as cq
import math

# --- part_1: Threaded_Rod ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(1000.0)
result = wp

cq.exporters.export(result, 'threaded_rod.step')