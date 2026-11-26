import cadquery as cq
import math

# --- part_1: Rubber Pad Base ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Threaded Spindle ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Lock Hex Nut ---
wp = cq.Workplane('XY').transformed(
    offset=(-9.5, -9.5, 44.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.5, -9.5)
wp = wp.lineTo(9.5, -9.5)
wp = wp.lineTo(9.5, 9.5)
wp = wp.lineTo(-9.5, 9.5)
wp = wp.lineTo(-9.5, -9.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'leveling_foot_pad.step')