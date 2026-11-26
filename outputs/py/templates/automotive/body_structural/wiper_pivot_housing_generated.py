import cadquery as cq
import math

# --- part_1: Pivot Spindle Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(55.0)
result = wp

# --- part_2: Mounting Flange Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(-40.0, -25.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -25.0)
wp = wp.lineTo(40.0, -25.0)
wp = wp.lineTo(40.0, 25.0)
wp = wp.lineTo(-40.0, 25.0)
wp = wp.lineTo(-40.0, -25.0)
wp = wp.close()
wp = wp.moveTo(40.0, 25.0).circle(14.0)
wp = wp.extrude(4.0)
result = result.union(wp)

# --- part_3: Bolt Hole Left ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, -25.0, -0.1),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(4.2)
result = result.cut(wp)

# --- part_4: Bolt Hole Right ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, -25.0, -0.1),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(4.2)
result = result.cut(wp)

cq.exporters.export(result, 'wiper_pivot_housing.step')