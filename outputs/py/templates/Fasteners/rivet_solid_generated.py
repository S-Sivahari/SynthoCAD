import cadquery as cq
import math

# --- part_1: Round_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.75)
wp = wp.extrude(3.0)
result = wp

# --- part_2: Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'rivet_solid.step')