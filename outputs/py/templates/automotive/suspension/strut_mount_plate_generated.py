import cadquery as cq
import math

# --- part_1: Mount Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(65.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Bearing Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(10.0)
result = result.cut(wp)

cq.exporters.export(result, 'strut_mount_plate.step')