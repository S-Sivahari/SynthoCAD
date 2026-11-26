import cadquery as cq
import math

# --- part_1: Hub_Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(50.0)
result = wp

# --- part_2: Mounting_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'splined_hub.step')