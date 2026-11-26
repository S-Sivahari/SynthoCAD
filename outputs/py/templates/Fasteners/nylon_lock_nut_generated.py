import cadquery as cq
import math

# --- part_1: Hex_Metal_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(4.5)
result = wp

# --- part_2: Nylon_Insert_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.5)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(3.5)
result = result.union(wp)

cq.exporters.export(result, 'nylon_lock_nut.step')