import cadquery as cq
import math

# --- part_1: Central Spine ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -0.35)
wp = wp.lineTo(20.0, -0.35)
wp = wp.lineTo(20.0, 0.35)
wp = wp.lineTo(-20.0, 0.35)
wp = wp.lineTo(-20.0, -0.35)
wp = wp.close()
wp = wp.extrude(900.0)
result = wp

# --- part_2: Front Cross Brace ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.7, 200.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -0.35)
wp = wp.lineTo(20.0, -0.35)
wp = wp.lineTo(20.0, 0.35)
wp = wp.lineTo(-20.0, 0.35)
wp = wp.lineTo(-20.0, -0.35)
wp = wp.close()
wp = wp.extrude(1400.0)
result = result.union(wp)

# --- part_3: Rear Cross Brace ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.7, 700.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -0.35)
wp = wp.lineTo(20.0, -0.35)
wp = wp.lineTo(20.0, 0.35)
wp = wp.lineTo(-20.0, 0.35)
wp = wp.lineTo(-20.0, -0.35)
wp = wp.close()
wp = wp.extrude(1400.0)
result = result.union(wp)

cq.exporters.export(result, 'hood_inner_frame.step')