import cadquery as cq
import math

# --- part_1: Top Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(3.0)
result = wp

# --- part_2: Barrel Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(6.0)
result = result.union(wp)

# --- part_3: Bottom Retention Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 9.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'grommet_panel.step')