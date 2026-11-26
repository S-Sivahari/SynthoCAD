import cadquery as cq
import math

# --- part_1: Base Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-50.0, -50.0)
wp = wp.lineTo(50.0, -50.0)
wp = wp.lineTo(50.0, 50.0)
wp = wp.lineTo(-50.0, 50.0)
wp = wp.lineTo(-50.0, -50.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = wp

# --- part_2: Center Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'floor_base_mount.step')