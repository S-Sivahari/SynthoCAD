import cadquery as cq
import math

# --- part_1: Hub_Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(55.0)
result = wp

# --- part_2: Drum_Flange_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 55.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.extrude(6.0)
result = result.union(wp)

cq.exporters.export(result, 'clutch_hub_spline.step')