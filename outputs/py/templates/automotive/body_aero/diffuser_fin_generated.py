import cadquery as cq
import math

# --- part_1: Fin Blade ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -30.0)
wp = wp.lineTo(1.5, -30.0)
wp = wp.lineTo(1.5, 30.0)
wp = wp.lineTo(-1.5, 30.0)
wp = wp.lineTo(-1.5, -30.0)
wp = wp.close()
wp = wp.extrude(400.0)
result = wp

# --- part_2: Front Attachment Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.5, -5.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -2.5)
wp = wp.lineTo(10.0, -2.5)
wp = wp.lineTo(10.0, 2.5)
wp = wp.lineTo(-10.0, 2.5)
wp = wp.lineTo(-10.0, -2.5)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_3: Rear Attachment Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.5, -5.0, 340.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -2.5)
wp = wp.lineTo(10.0, -2.5)
wp = wp.lineTo(10.0, 2.5)
wp = wp.lineTo(-10.0, 2.5)
wp = wp.lineTo(-10.0, -2.5)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

cq.exporters.export(result, 'diffuser_fin.step')