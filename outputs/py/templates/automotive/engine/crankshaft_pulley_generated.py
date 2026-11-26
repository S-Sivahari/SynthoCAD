import cadquery as cq
import math

# --- part_1: Hub_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(55.0)
result = wp

# --- part_2: Pulley_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 43.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'crankshaft_pulley.step')