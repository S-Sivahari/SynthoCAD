import cadquery as cq
import math

# --- part_1: Flat Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -20.0)
wp = wp.lineTo(40.0, -20.0)
wp = wp.lineTo(40.0, 20.0)
wp = wp.lineTo(-40.0, 20.0)
wp = wp.lineTo(-40.0, -20.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

cq.exporters.export(result, 'joint_plate_flat.step')