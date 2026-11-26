import cadquery as cq
import math

# --- part_1: Side Plate Left ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -50.0)
wp = wp.lineTo(4.0, -50.0)
wp = wp.lineTo(4.0, 50.0)
wp = wp.lineTo(-4.0, 50.0)
wp = wp.lineTo(-4.0, -50.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = wp

# --- part_2: Side Plate Right ---
wp = cq.Workplane('XY').transformed(
    offset=(42.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -50.0)
wp = wp.lineTo(4.0, -50.0)
wp = wp.lineTo(4.0, 50.0)
wp = wp.lineTo(-4.0, 50.0)
wp = wp.lineTo(-4.0, -50.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_3: Top Bushing Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(4.0, 25.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(42.0)
result = result.union(wp)

# --- part_4: Bottom Bushing Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(4.0, 25.0, 100.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(42.0)
result = result.union(wp)

cq.exporters.export(result, 'leaf_spring_shackle.step')