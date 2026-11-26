import cadquery as cq
import math

# --- part_1: Grille Frame ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-300.0, -100.0)
wp = wp.lineTo(300.0, -100.0)
wp = wp.lineTo(300.0, 100.0)
wp = wp.lineTo(-300.0, 100.0)
wp = wp.lineTo(-300.0, -100.0)
wp = wp.close()
wp = wp.moveTo(-295.0, -95.0)
wp = wp.lineTo(295.0, -95.0)
wp = wp.lineTo(295.0, 95.0)
wp = wp.lineTo(-295.0, 95.0)
wp = wp.lineTo(-295.0, -95.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Mid Horizontal Bar ---
wp = cq.Workplane('XY').transformed(
    offset=(5.0, 97.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-295.0, -2.0)
wp = wp.lineTo(295.0, -2.0)
wp = wp.lineTo(295.0, 2.0)
wp = wp.lineTo(-295.0, 2.0)
wp = wp.lineTo(-295.0, -2.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_3: Lower Horizontal Bar ---
wp = cq.Workplane('XY').transformed(
    offset=(5.0, 50.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-295.0, -2.0)
wp = wp.lineTo(295.0, -2.0)
wp = wp.lineTo(295.0, 2.0)
wp = wp.lineTo(-295.0, 2.0)
wp = wp.lineTo(-295.0, -2.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_4: Upper Horizontal Bar ---
wp = cq.Workplane('XY').transformed(
    offset=(5.0, 150.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-295.0, -2.0)
wp = wp.lineTo(295.0, -2.0)
wp = wp.lineTo(295.0, 2.0)
wp = wp.lineTo(-295.0, 2.0)
wp = wp.lineTo(-295.0, -2.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'grille_mesh_pattern.step')