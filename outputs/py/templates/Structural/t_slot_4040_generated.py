import cadquery as cq
import math

# --- part_1: Outer Profile ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -20.0)
wp = wp.lineTo(20.0, -20.0)
wp = wp.lineTo(20.0, 20.0)
wp = wp.lineTo(-20.0, 20.0)
wp = wp.lineTo(-20.0, -20.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = wp

# --- part_2: Center Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.25)
wp = wp.extrude(500.0)
result = result.cut(wp)

# --- part_3: Horizontal T-Slot Cut ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, -4.1, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -4.1)
wp = wp.lineTo(20.0, -4.1)
wp = wp.lineTo(20.0, 4.1)
wp = wp.lineTo(-20.0, 4.1)
wp = wp.lineTo(-20.0, -4.1)
wp = wp.close()
wp = wp.extrude(500.0)
result = result.cut(wp)

# --- part_4: Vertical T-Slot Cut ---
wp = cq.Workplane('XY').transformed(
    offset=(-4.1, -20.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.1, -20.0)
wp = wp.lineTo(4.1, -20.0)
wp = wp.lineTo(4.1, 20.0)
wp = wp.lineTo(-4.1, 20.0)
wp = wp.lineTo(-4.1, -20.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = result.cut(wp)

cq.exporters.export(result, 't_slot_4040.step')