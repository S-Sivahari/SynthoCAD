import cadquery as cq
import math

# --- part_1: Outer Profile ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -20.0)
wp = wp.lineTo(10.0, -20.0)
wp = wp.lineTo(10.0, 20.0)
wp = wp.lineTo(-10.0, 20.0)
wp = wp.lineTo(-10.0, -20.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = wp

# --- part_2: Center Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.75)
wp = wp.extrude(500.0)
result = result.cut(wp)

# --- part_3: V-Slot Channel ---
wp = cq.Workplane('XY').transformed(
    offset=(-10.0, -3.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-5.0, -1.5)
wp = wp.lineTo(5.0, -1.5)
wp = wp.lineTo(5.0, 1.5)
wp = wp.lineTo(-5.0, 1.5)
wp = wp.lineTo(-5.0, -1.5)
wp = wp.close()
wp = wp.extrude(500.0)
result = result.cut(wp)

cq.exporters.export(result, 'v_slot_2040.step')