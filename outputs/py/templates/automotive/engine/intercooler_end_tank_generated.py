import cadquery as cq
import math

# --- part_1: End Tank Box ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -30.0)
wp = wp.lineTo(40.0, -30.0)
wp = wp.lineTo(40.0, 30.0)
wp = wp.lineTo(-40.0, 30.0)
wp = wp.lineTo(-40.0, -30.0)
wp = wp.close()
wp = wp.moveTo(-37.0, -27.0)
wp = wp.lineTo(37.0, -27.0)
wp = wp.lineTo(37.0, 27.0)
wp = wp.lineTo(-37.0, 27.0)
wp = wp.lineTo(-37.0, -27.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = wp

# --- part_2: Charge Air Port ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'intercooler_end_tank.step')