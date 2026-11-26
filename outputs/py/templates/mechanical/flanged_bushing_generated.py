import cadquery as cq
import math

# --- part_1: Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(2.0)
result = wp

# --- part_2: Bushing_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'flanged_bushing.step')