import cadquery as cq
import math

# --- part_1: Cross-Car Beam ---
wp = cq.Workplane('XY').transformed(
    offset=(-650.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(27.0)
wp = wp.extrude(1300.0)
result = wp

# --- part_2: Centre Stack Box ---
wp = cq.Workplane('XY').transformed(
    offset=(-100.0, 0.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-100.0, -90.0)
wp = wp.lineTo(100.0, -90.0)
wp = wp.lineTo(100.0, 90.0)
wp = wp.lineTo(-100.0, 90.0)
wp = wp.lineTo(-100.0, -90.0)
wp = wp.close()
wp = wp.extrude(80.0)
result = result.union(wp)

cq.exporters.export(result, 'dashboard_substrate.step')