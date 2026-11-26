import cadquery as cq
import math

# --- part_1: Heat Shield Panel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-200.0, -100.0)
wp = wp.lineTo(200.0, -100.0)
wp = wp.lineTo(200.0, 100.0)
wp = wp.lineTo(-200.0, 100.0)
wp = wp.lineTo(-200.0, -100.0)
wp = wp.close()
wp = wp.extrude(0.6)
result = wp

# --- part_2: Representative Dimple ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 0.0, 0.6),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_3: Left Mounting Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -15.0, 0.6),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -7.5)
wp = wp.lineTo(10.0, -7.5)
wp = wp.lineTo(10.0, 7.5)
wp = wp.lineTo(-10.0, 7.5)
wp = wp.lineTo(-10.0, -7.5)
wp = wp.close()
wp = wp.extrude(0.6)
result = result.union(wp)

# --- part_4: Right Mounting Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(380.0, -15.0, 0.6),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -7.5)
wp = wp.lineTo(10.0, -7.5)
wp = wp.lineTo(10.0, 7.5)
wp = wp.lineTo(-10.0, 7.5)
wp = wp.lineTo(-10.0, -7.5)
wp = wp.close()
wp = wp.extrude(0.6)
result = result.union(wp)

cq.exporters.export(result, 'heat_shield_dimpled.step')