import cadquery as cq
import math

# --- part_1: Lever Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-55.0, -9.0)
wp = wp.lineTo(55.0, -9.0)
wp = wp.lineTo(55.0, 9.0)
wp = wp.lineTo(-55.0, 9.0)
wp = wp.lineTo(-55.0, -9.0)
wp = wp.close()
wp = wp.extrude(6.0)
result = wp

# --- part_2: Clamp Bar Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(100.0, 5.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -10.0)
wp = wp.lineTo(4.0, -10.0)
wp = wp.lineTo(4.0, 10.0)
wp = wp.lineTo(-4.0, 10.0)
wp = wp.lineTo(-4.0, -10.0)
wp = wp.close()
wp = wp.extrude(6.0)
result = result.cut(wp)

cq.exporters.export(result, 'toggle_clamp_handle.step')