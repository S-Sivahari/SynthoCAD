import cadquery as cq
import math

# --- part_1: Bezel Flange Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(4.0)
result = wp

# --- part_2: Boot Collar Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(29.0)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'shift_boot_ring.step')