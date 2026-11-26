import cadquery as cq
import math

# --- part_1: Clamp Band ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(14.4)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Screw Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, -6.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -6.0)
wp = wp.lineTo(10.0, -6.0)
wp = wp.lineTo(10.0, 6.0)
wp = wp.lineTo(-10.0, 6.0)
wp = wp.lineTo(-10.0, -6.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'hose_clamp_worm.step')