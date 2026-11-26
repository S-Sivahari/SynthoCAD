import cadquery as cq
import math

# --- part_1: Ring_Gear_Band ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(92.5)
wp = wp.moveTo(0.0, 0.0).circle(78.0)
wp = wp.extrude(32.0)
result = wp

# --- part_2: Clutch_Drum ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 32.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(92.5)
wp = wp.moveTo(0.0, 0.0).circle(85.0)
wp = wp.extrude(60.0)
result = result.union(wp)

cq.exporters.export(result, 'planetary_ring_gear.step')