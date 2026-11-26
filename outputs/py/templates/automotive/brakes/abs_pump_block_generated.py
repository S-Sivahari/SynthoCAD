import cadquery as cq
import math

# --- part_1: HCU Block ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-60.0, -40.0)
wp = wp.lineTo(60.0, -40.0)
wp = wp.lineTo(60.0, 40.0)
wp = wp.lineTo(-60.0, 40.0)
wp = wp.lineTo(-60.0, -40.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = wp

# --- part_2: Solenoid Valve Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 40.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(40.0)
result = result.cut(wp)

# --- part_3: Pump Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 40.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(45.0)
result = result.cut(wp)

cq.exporters.export(result, 'abs_pump_block.step')