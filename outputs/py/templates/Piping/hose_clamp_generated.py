import cadquery as cq
import math

# --- part_1: Clamp_Band ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(10.0)
result = wp

cq.exporters.export(result, 'hose_clamp.step')