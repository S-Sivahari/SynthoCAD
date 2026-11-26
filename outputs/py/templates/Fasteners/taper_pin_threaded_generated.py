import cadquery as cq
import math

# --- part_1: Taper_Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.25)
wp = wp.extrude(40.0)
result = wp

cq.exporters.export(result, 'taper_pin_threaded.step')