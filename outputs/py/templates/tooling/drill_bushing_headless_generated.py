import cadquery as cq
import math

# --- part_1: Drill Bushing Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.moveTo(0.0, 0.0).circle(5.25)
wp = wp.extrude(20.0)
result = wp

cq.exporters.export(result, 'drill_bushing_headless.step')