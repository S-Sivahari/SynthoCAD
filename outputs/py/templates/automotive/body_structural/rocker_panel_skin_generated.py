import cadquery as cq
import math

# --- part_1: Outer Skin Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.4, -45.0)
wp = wp.lineTo(0.4, -45.0)
wp = wp.lineTo(0.4, 45.0)
wp = wp.lineTo(-0.4, 45.0)
wp = wp.lineTo(-0.4, -45.0)
wp = wp.close()
wp = wp.extrude(1200.0)
result = wp

# --- part_2: Bottom Soffit ---
wp = cq.Workplane('XY').transformed(
    offset=(0.8, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -0.4)
wp = wp.lineTo(30.0, -0.4)
wp = wp.lineTo(30.0, 0.4)
wp = wp.lineTo(-30.0, 0.4)
wp = wp.lineTo(-30.0, -0.4)
wp = wp.close()
wp = wp.extrude(1200.0)
result = result.union(wp)

# --- part_3: Lower Pinch Weld Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.8, -16.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-8.0, -0.4)
wp = wp.lineTo(8.0, -0.4)
wp = wp.lineTo(8.0, 0.4)
wp = wp.lineTo(-8.0, 0.4)
wp = wp.lineTo(-8.0, -0.4)
wp = wp.close()
wp = wp.extrude(1200.0)
result = result.union(wp)

cq.exporters.export(result, 'rocker_panel_skin.step')