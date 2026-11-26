import cadquery as cq
import math

# --- part_1: Cover Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(110.0)
wp = wp.extrude(4.0)
result = wp

# --- part_2: Cover Dome Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(106.0)
wp = wp.moveTo(0.0, 0.0).circle(102.0)
wp = wp.extrude(36.0)
result = result.union(wp)

# --- part_3: Drain Plug Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -95.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'differential_cover.step')