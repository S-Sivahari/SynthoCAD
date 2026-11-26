import cadquery as cq
import math

# --- part_1: Spider_Element ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(14.0)
result = wp

cq.exporters.export(result, 'jaw_coupling_spider.step')