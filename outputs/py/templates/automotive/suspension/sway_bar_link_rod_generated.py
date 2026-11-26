import cadquery as cq
import math

# --- part_1: Link Rod Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(120.0)
result = wp

# --- part_2: Top Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 11.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_3: Bottom Eye ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 11.0, 120.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'sway_bar_link_rod.step')