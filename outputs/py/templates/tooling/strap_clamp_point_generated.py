import cadquery as cq
import math

# --- part_1: Clamp Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -12.5)
wp = wp.lineTo(40.0, -12.5)
wp = wp.lineTo(40.0, 12.5)
wp = wp.lineTo(-40.0, 12.5)
wp = wp.lineTo(-40.0, -12.5)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Step Pad ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -12.5)
wp = wp.lineTo(20.0, -12.5)
wp = wp.lineTo(20.0, 12.5)
wp = wp.lineTo(-20.0, 12.5)
wp = wp.lineTo(-20.0, -12.5)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Bolt Clearance Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(34.5, 6.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.5)
wp = wp.extrude(30.0)
result = result.cut(wp)

cq.exporters.export(result, 'strap_clamp_point.step')