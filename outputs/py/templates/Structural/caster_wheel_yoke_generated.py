import cadquery as cq
import math

# --- part_1: Top Mounting Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -40.0)
wp = wp.lineTo(40.0, -40.0)
wp = wp.lineTo(40.0, 40.0)
wp = wp.lineTo(-40.0, 40.0)
wp = wp.lineTo(-40.0, -40.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = wp

# --- part_2: Yoke Left Side Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(-3.0, -20.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -20.0)
wp = wp.lineTo(1.5, -20.0)
wp = wp.lineTo(1.5, 20.0)
wp = wp.lineTo(-1.5, 20.0)
wp = wp.lineTo(-1.5, -20.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Yoke Right Side Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -20.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -20.0)
wp = wp.lineTo(1.5, -20.0)
wp = wp.lineTo(1.5, 20.0)
wp = wp.lineTo(-1.5, 20.0)
wp = wp.lineTo(-1.5, -20.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_4: Axle Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(-3.0, 20.0, 32.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(46.0)
result = result.union(wp)

cq.exporters.export(result, 'caster_wheel_yoke.step')