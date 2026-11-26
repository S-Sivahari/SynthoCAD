import cadquery as cq
import math

# --- part_1: Hub Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(28.0)
result = wp

# --- part_2: Splined Column Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.5)
wp = wp.extrude(28.0)
result = result.cut(wp)

# --- part_3: Airbag Location Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 28.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.moveTo(0.0, 0.0).circle(49.0)
wp = wp.extrude(6.0)
result = result.union(wp)

cq.exporters.export(result, 'steering_wheel_hub.step')