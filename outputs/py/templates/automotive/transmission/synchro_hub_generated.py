import cadquery as cq
import math

# --- part_1: Hub_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(37.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(28.0)
result = wp

cq.exporters.export(result, 'synchro_hub.step')