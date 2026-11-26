import cadquery as cq
import math

# --- part_1: Knuckle Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -60.0)
wp = wp.lineTo(40.0, -60.0)
wp = wp.lineTo(40.0, 60.0)
wp = wp.lineTo(-40.0, 60.0)
wp = wp.lineTo(-40.0, -60.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = wp

# --- part_2: Spindle Stub ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 20.0, 60.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(80.0)
result = result.union(wp)

# --- part_3: Upper Ball Joint Tower ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, 110.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

# --- part_4: Lower Ball Joint Tower ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, -28.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

cq.exporters.export(result, 'steering_knuckle_spindle.step')