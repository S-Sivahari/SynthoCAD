import cadquery as cq
import math

# --- part_1: Hex Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-7.0, -7.0)
wp = wp.lineTo(7.0, -7.0)
wp = wp.lineTo(7.0, 7.0)
wp = wp.lineTo(-7.0, 7.0)
wp = wp.lineTo(-7.0, -7.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Threaded Tail ---
wp = cq.Workplane('XY').transformed(
    offset=(-5.0, -5.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Through Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(-5.0, -5.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

cq.exporters.export(result, 'pneumatic_fitting_push.step')