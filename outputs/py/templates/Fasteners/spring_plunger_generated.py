import cadquery as cq
import math

# --- part_1: Plunger_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Ball_Protrusion ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(2.0)
result = result.union(wp)

cq.exporters.export(result, 'spring_plunger.step')