import cadquery as cq
import math

# --- part_1: Woodruff_Key ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.5)
wp = wp.extrude(5.0)
result = wp

cq.exporters.export(result, 'woodruff_key_metric.step')