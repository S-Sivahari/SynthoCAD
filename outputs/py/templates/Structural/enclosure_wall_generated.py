import cadquery as cq
import math

# --- part_1: Main Panel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-150.0, -100.0)
wp = wp.lineTo(150.0, -100.0)
wp = wp.lineTo(150.0, 100.0)
wp = wp.lineTo(-150.0, 100.0)
wp = wp.lineTo(-150.0, -100.0)
wp = wp.close()
wp = wp.extrude(2.0)
result = wp

# --- part_2: Bottom Lip Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 2.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-150.0, -7.5)
wp = wp.lineTo(150.0, -7.5)
wp = wp.lineTo(150.0, 7.5)
wp = wp.lineTo(-150.0, 7.5)
wp = wp.lineTo(-150.0, -7.5)
wp = wp.close()
wp = wp.extrude(15.0)
result = result.union(wp)

# --- part_3: Top Lip Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 185.0, 2.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-150.0, -7.5)
wp = wp.lineTo(150.0, -7.5)
wp = wp.lineTo(150.0, 7.5)
wp = wp.lineTo(-150.0, 7.5)
wp = wp.lineTo(-150.0, -7.5)
wp = wp.close()
wp = wp.extrude(15.0)
result = result.union(wp)

cq.exporters.export(result, 'enclosure_wall.step')