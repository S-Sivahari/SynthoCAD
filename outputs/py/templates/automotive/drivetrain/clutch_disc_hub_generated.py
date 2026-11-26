import cadquery as cq
import math

# --- part_1: Splined_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(25.0)
result = wp

# --- part_2: Friction_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 10.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(120.0)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.extrude(4.0)
result = result.union(wp)

cq.exporters.export(result, 'clutch_disc_hub.step')