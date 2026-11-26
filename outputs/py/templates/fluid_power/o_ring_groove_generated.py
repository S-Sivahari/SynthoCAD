import cadquery as cq
import math

# --- part_1: Flange Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: O-Ring Groove ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(3.5)
result = result.cut(wp)

cq.exporters.export(result, 'o_ring_groove.step')