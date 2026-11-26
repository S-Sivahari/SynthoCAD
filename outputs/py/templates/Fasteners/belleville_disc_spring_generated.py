import cadquery as cq
import math

# --- part_1: Disc_Spring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(10.2)
wp = wp.extrude(3.5)
result = wp

cq.exporters.export(result, 'belleville_disc_spring.step')