import cadquery as cq
import math

# --- part_1: Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Pin_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(55.0)
result = result.union(wp)

cq.exporters.export(result, 'clevis_pin.step')