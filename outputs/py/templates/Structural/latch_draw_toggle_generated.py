import cadquery as cq
import math

# --- part_1: Latch Body Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-35.0, -14.0)
wp = wp.lineTo(35.0, -14.0)
wp = wp.lineTo(35.0, 14.0)
wp = wp.lineTo(-35.0, 14.0)
wp = wp.lineTo(-35.0, -14.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = wp

# --- part_2: Hook Jaw ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 9.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-5.0, -5.0)
wp = wp.lineTo(5.0, -5.0)
wp = wp.lineTo(5.0, 5.0)
wp = wp.lineTo(-5.0, 5.0)
wp = wp.lineTo(-5.0, -5.0)
wp = wp.close()
wp = wp.extrude(18.0)
result = result.union(wp)

cq.exporters.export(result, 'latch_draw_toggle.step')