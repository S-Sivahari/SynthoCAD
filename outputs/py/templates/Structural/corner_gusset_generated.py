import cadquery as cq
import math

# --- part_1: Gusset_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(40.0, 0.0)
wp = wp.lineTo(0.0, 40.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Mounting_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 10.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

cq.exporters.export(result, 'corner_gusset.step')