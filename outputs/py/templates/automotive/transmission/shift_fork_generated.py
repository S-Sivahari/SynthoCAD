import cadquery as cq
import math

# --- part_1: Rail_Collar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Crossbar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 30.0),
    rotate=(90.0, 0.0, 0.0)
).transformed(offset=(0, 0, -4.0))
wp = wp.moveTo(-45.0, -4.0)
wp = wp.lineTo(45.0, -4.0)
wp = wp.lineTo(45.0, 4.0)
wp = wp.lineTo(-45.0, 4.0)
wp = wp.lineTo(-45.0, -4.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Left_Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(-45.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -4.0)
wp = wp.lineTo(4.0, -4.0)
wp = wp.lineTo(4.0, 4.0)
wp = wp.lineTo(-4.0, 4.0)
wp = wp.lineTo(-4.0, -4.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

# --- part_4: Right_Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(37.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -4.0)
wp = wp.lineTo(4.0, -4.0)
wp = wp.lineTo(4.0, 4.0)
wp = wp.lineTo(-4.0, 4.0)
wp = wp.lineTo(-4.0, -4.0)
wp = wp.close()
wp = wp.extrude(40.0)
result = result.union(wp)

cq.exporters.export(result, 'shift_fork.step')