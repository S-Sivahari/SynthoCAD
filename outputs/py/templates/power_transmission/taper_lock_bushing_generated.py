import cadquery as cq
import math

# --- part_1: Taper_Bush ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(45.0)
result = wp

cq.exporters.export(result, 'taper_lock_bushing.step')