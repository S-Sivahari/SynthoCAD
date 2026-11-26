import cadquery as cq
import math

# --- part_1: Hex_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.62)
wp = wp.extrude(5.0)
result = wp

# --- part_2: Threaded_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Nipple_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -9.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.5)
wp = wp.extrude(9.0)
result = result.union(wp)

cq.exporters.export(result, 'grease_zerk_fitting.step')