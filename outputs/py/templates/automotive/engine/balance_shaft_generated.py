import cadquery as cq
import math

# --- part_1: Shaft_Core ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(260.0)
result = wp

# --- part_2: Eccentric_Mass ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 0.0, 100.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'balance_shaft.step')