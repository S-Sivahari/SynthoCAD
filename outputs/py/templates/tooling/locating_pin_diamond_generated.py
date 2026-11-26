import cadquery as cq
import math

# --- part_1: Head Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Precision Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Diamond Relief Flats ---
wp = cq.Workplane('XY').transformed(
    offset=(-5.0, -3.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-5.0, -3.0)
wp = wp.lineTo(5.0, -3.0)
wp = wp.lineTo(5.0, 3.0)
wp = wp.lineTo(-5.0, 3.0)
wp = wp.lineTo(-5.0, -3.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'locating_pin_diamond.step')