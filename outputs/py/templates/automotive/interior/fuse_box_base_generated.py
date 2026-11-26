import cadquery as cq
import math

# --- part_1: Box Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-90.0, -60.0)
wp = wp.lineTo(90.0, -60.0)
wp = wp.lineTo(90.0, 60.0)
wp = wp.lineTo(-90.0, 60.0)
wp = wp.lineTo(-90.0, -60.0)
wp = wp.close()
wp = wp.moveTo(-87.0, -57.0)
wp = wp.lineTo(87.0, -57.0)
wp = wp.lineTo(87.0, 57.0)
wp = wp.lineTo(-87.0, 57.0)
wp = wp.lineTo(-87.0, -57.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = wp

# --- part_2: Internal Mid Rib ---
wp = cq.Workplane('XY').transformed(
    offset=(3.0, 60.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-87.0, -1.0)
wp = wp.lineTo(87.0, -1.0)
wp = wp.lineTo(87.0, 1.0)
wp = wp.lineTo(-87.0, 1.0)
wp = wp.lineTo(-87.0, -1.0)
wp = wp.close()
wp = wp.extrude(55.0)
result = result.union(wp)

# --- part_3: Internal Cross Rib ---
wp = cq.Workplane('XY').transformed(
    offset=(90.0, 3.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.0, -28.5)
wp = wp.lineTo(1.0, -28.5)
wp = wp.lineTo(1.0, 28.5)
wp = wp.lineTo(-1.0, 28.5)
wp = wp.lineTo(-1.0, -28.5)
wp = wp.close()
wp = wp.extrude(55.0)
result = result.union(wp)

cq.exporters.export(result, 'fuse_box_base.step')