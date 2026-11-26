import cadquery as cq
import math

# --- part_1: Cam_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Cam_Lobe ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(4.75, 0.0).circle(19.75)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'camshaft_lobe.step')