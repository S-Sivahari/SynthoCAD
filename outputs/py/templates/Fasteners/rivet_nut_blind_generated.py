import cadquery as cq
import math

# --- part_1: Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.5)
wp = wp.extrude(2.0)
result = wp

# --- part_2: Threaded_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 2.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.5)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'rivet_nut_blind.step')