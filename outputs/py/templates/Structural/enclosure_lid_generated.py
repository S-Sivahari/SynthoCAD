import cadquery as cq
import math

# --- part_1: Top Panel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-160.0, -110.0)
wp = wp.lineTo(160.0, -110.0)
wp = wp.lineTo(160.0, 110.0)
wp = wp.lineTo(-160.0, 110.0)
wp = wp.lineTo(-160.0, -110.0)
wp = wp.close()
wp = wp.extrude(2.0)
result = wp

# --- part_2: Front Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -18.0, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-160.0, -1.0)
wp = wp.lineTo(160.0, -1.0)
wp = wp.lineTo(160.0, 1.0)
wp = wp.lineTo(-160.0, 1.0)
wp = wp.lineTo(-160.0, -1.0)
wp = wp.close()
wp = wp.extrude(18.0)
result = result.union(wp)

# --- part_3: Rear Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 220.0, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-160.0, -1.0)
wp = wp.lineTo(160.0, -1.0)
wp = wp.lineTo(160.0, 1.0)
wp = wp.lineTo(-160.0, 1.0)
wp = wp.lineTo(-160.0, -1.0)
wp = wp.close()
wp = wp.extrude(18.0)
result = result.union(wp)

cq.exporters.export(result, 'enclosure_lid.step')