import cadquery as cq
import math

# --- part_1: Taper_Key_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-5.0, -4.0)
wp = wp.lineTo(5.0, -4.0)
wp = wp.lineTo(5.0, 4.0)
wp = wp.lineTo(-5.0, 4.0)
wp = wp.lineTo(-5.0, -4.0)
wp = wp.close()
wp = wp.extrude(56.0)
result = wp

# --- part_2: Gib_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 56.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-7.0, -8.0)
wp = wp.lineTo(7.0, -8.0)
wp = wp.lineTo(7.0, 8.0)
wp = wp.lineTo(-7.0, 8.0)
wp = wp.lineTo(-7.0, -8.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'gib_head_key.step')