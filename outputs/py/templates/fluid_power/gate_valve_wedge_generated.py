import cadquery as cq
import math

# --- part_1: Wedge Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(22.0)
result = wp

# --- part_2: Stem T-Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(-9.0, 35.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.0, -7.0)
wp = wp.lineTo(9.0, -7.0)
wp = wp.lineTo(9.0, 7.0)
wp = wp.lineTo(-9.0, 7.0)
wp = wp.lineTo(-9.0, -7.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'gate_valve_wedge.step')