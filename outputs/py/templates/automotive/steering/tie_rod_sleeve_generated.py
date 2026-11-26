import cadquery as cq
import math

# --- part_1: Sleeve Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(80.0)
result = wp

# --- part_2: Hex Middle ---
wp = cq.Workplane('XY').transformed(
    offset=(-11.0, -11.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-11.0, -11.0)
wp = wp.lineTo(11.0, -11.0)
wp = wp.lineTo(11.0, 11.0)
wp = wp.lineTo(-11.0, 11.0)
wp = wp.lineTo(-11.0, -11.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'tie_rod_sleeve.step')