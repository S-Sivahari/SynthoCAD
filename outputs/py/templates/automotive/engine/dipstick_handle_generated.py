import cadquery as cq
import math

# --- part_1: Dipstick Rod ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(350.0)
result = wp

# --- part_2: Handle Grip ---
wp = cq.Workplane('XY').transformed(
    offset=(-12.5, -15.0, 350.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-12.5, -15.0)
wp = wp.lineTo(12.5, -15.0)
wp = wp.lineTo(12.5, 15.0)
wp = wp.lineTo(-12.5, 15.0)
wp = wp.lineTo(-12.5, -15.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'dipstick_handle.step')