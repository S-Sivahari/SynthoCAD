import cadquery as cq
import math

# --- part_1: Square_Profile ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -10.0)
wp = wp.lineTo(10.0, -10.0)
wp = wp.lineTo(10.0, 10.0)
wp = wp.lineTo(-10.0, 10.0)
wp = wp.lineTo(-10.0, -10.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = wp

# --- part_2: Center_Cavity ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -4.0)
wp = wp.lineTo(4.0, -4.0)
wp = wp.lineTo(4.0, 4.0)
wp = wp.lineTo(-4.0, 4.0)
wp = wp.lineTo(-4.0, -4.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = result.cut(wp)

# --- part_3: T_Slot_Top ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.0, 10.0)
wp = wp.lineTo(2.0, 10.0)
wp = wp.lineTo(2.0, 6.0)
wp = wp.lineTo(-2.0, 6.0)
wp = wp.lineTo(-2.0, 10.0)
wp = wp.close()
wp = wp.extrude(500.0)
result = result.cut(wp)

cq.exporters.export(result, 't_slot_extrusion.step')