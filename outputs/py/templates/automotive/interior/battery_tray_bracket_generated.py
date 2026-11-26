import cadquery as cq
import math

# --- part_1: Base Pan ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-175.0, -87.5)
wp = wp.lineTo(175.0, -87.5)
wp = wp.lineTo(175.0, 87.5)
wp = wp.lineTo(-175.0, 87.5)
wp = wp.lineTo(-175.0, -87.5)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Front Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-175.0, -1.5)
wp = wp.lineTo(175.0, -1.5)
wp = wp.lineTo(175.0, 1.5)
wp = wp.lineTo(-175.0, 1.5)
wp = wp.lineTo(-175.0, -1.5)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_3: Rear Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 175.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-175.0, -1.5)
wp = wp.lineTo(175.0, -1.5)
wp = wp.lineTo(175.0, 1.5)
wp = wp.lineTo(-175.0, 1.5)
wp = wp.lineTo(-175.0, -1.5)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_4: Left Side Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -87.5)
wp = wp.lineTo(1.5, -87.5)
wp = wp.lineTo(1.5, 87.5)
wp = wp.lineTo(-1.5, 87.5)
wp = wp.lineTo(-1.5, -87.5)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

# --- part_5: Right Side Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(350.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -87.5)
wp = wp.lineTo(1.5, -87.5)
wp = wp.lineTo(1.5, 87.5)
wp = wp.lineTo(-1.5, 87.5)
wp = wp.lineTo(-1.5, -87.5)
wp = wp.close()
wp = wp.extrude(100.0)
result = result.union(wp)

cq.exporters.export(result, 'battery_tray_bracket.step')