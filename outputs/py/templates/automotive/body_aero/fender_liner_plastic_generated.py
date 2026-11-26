import cadquery as cq
import math

# --- part_1: Arch Liner Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(380.0)
wp = wp.moveTo(0.0, 0.0).circle(376.5)
wp = wp.extrude(200.0)
result = wp

# --- part_2: Mounting Flange Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(400.0)
wp = wp.moveTo(0.0, 0.0).circle(380.0)
wp = wp.extrude(4.0)
result = result.union(wp)

cq.exporters.export(result, 'fender_liner_plastic.step')