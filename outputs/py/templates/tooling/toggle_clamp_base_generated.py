import cadquery as cq
import math

# --- part_1: Base Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-45.0, -19.0)
wp = wp.lineTo(45.0, -19.0)
wp = wp.lineTo(45.0, 19.0)
wp = wp.lineTo(-45.0, 19.0)
wp = wp.lineTo(-45.0, -19.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = wp

# --- part_2: Left Pivot Ear ---
wp = cq.Workplane('XY').transformed(
    offset=(-4.0, -19.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -19.0)
wp = wp.lineTo(4.0, -19.0)
wp = wp.lineTo(4.0, 19.0)
wp = wp.lineTo(-4.0, 19.0)
wp = wp.lineTo(-4.0, -19.0)
wp = wp.close()
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_3: Right Pivot Ear ---
wp = cq.Workplane('XY').transformed(
    offset=(-4.0, -19.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -19.0)
wp = wp.lineTo(4.0, -19.0)
wp = wp.lineTo(4.0, 19.0)
wp = wp.lineTo(-4.0, 19.0)
wp = wp.lineTo(-4.0, -19.0)
wp = wp.close()
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'toggle_clamp_base.step')