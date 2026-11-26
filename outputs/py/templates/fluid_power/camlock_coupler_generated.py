import cadquery as cq
import math

# --- part_1: Coupler Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(29.0)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(50.0)
result = wp

# --- part_2: Hose Tail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(27.5)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Cam Arm Left ---
wp = cq.Workplane('XY').transformed(
    offset=(29.0, -6.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -6.0)
wp = wp.lineTo(9.0, -6.0)
wp = wp.lineTo(9.0, 6.0)
wp = wp.lineTo(-9.0, 6.0)
wp = wp.lineTo(-9.0, -6.0)
wp = wp.close()
wp = wp.extrude(24.0)
result = result.union(wp)

# --- part_4: Cam Arm Right ---
wp = cq.Workplane('XY').transformed(
    offset=(-47.0, -6.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -6.0)
wp = wp.lineTo(9.0, -6.0)
wp = wp.lineTo(9.0, 6.0)
wp = wp.lineTo(-9.0, 6.0)
wp = wp.lineTo(-9.0, -6.0)
wp = wp.close()
wp = wp.extrude(24.0)
result = result.union(wp)

cq.exporters.export(result, 'camlock_coupler.step')