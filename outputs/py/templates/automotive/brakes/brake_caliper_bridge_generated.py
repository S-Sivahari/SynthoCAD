import cadquery as cq
import math

# --- part_1: Caliper Body Block ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-65.0, -40.0)
wp = wp.lineTo(65.0, -40.0)
wp = wp.lineTo(65.0, 40.0)
wp = wp.lineTo(-65.0, 40.0)
wp = wp.lineTo(-65.0, -40.0)
wp = wp.close()
wp = wp.extrude(90.0)
result = wp

# --- part_2: Rotor Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 29.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-65.0, -40.0)
wp = wp.lineTo(65.0, -40.0)
wp = wp.lineTo(65.0, 40.0)
wp = wp.lineTo(-65.0, 40.0)
wp = wp.lineTo(-65.0, -40.0)
wp = wp.close()
wp = wp.extrude(32.0)
result = result.cut(wp)

# --- part_3: Piston Bore Outer ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 90.0, 20.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

cq.exporters.export(result, 'brake_caliper_bridge.step')