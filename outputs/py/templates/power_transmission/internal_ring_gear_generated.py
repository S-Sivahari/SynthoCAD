import cadquery as cq
import math

# --- part_1: Ring_Gear_Band ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.extrude(18.0)
result = wp

cq.exporters.export(result, 'internal_ring_gear.step')