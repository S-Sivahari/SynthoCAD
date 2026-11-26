import cadquery as cq
import math

# --- part_1: Flange Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(76.0)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(19.0)
result = wp

# --- part_2: Raised Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 19.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(36.5)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(2.0)
result = result.union(wp)

cq.exporters.export(result, 'pipe_flange_ansi.step')