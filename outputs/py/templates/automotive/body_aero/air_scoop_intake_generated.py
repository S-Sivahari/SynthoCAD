import cadquery as cq
import math

# --- part_1: Scoop Duct Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(120.0, 0.0)
wp = wp.lineTo(120.0, 60.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(200.0)
result = wp

# --- part_2: Base Mounting Lip Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(-10.0, -3.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(100.0, 0.0)
wp = wp.lineTo(100.0, 3.0)
wp = wp.lineTo(0.0, 3.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(200.0)
result = result.union(wp)

cq.exporters.export(result, 'air_scoop_intake.step')