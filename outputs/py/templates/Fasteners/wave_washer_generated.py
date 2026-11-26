import cadquery as cq
import math

# --- part_1: Wave_Washer ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(3.0)
result = wp

cq.exporters.export(result, 'wave_washer.step')