import cadquery as cq
import math

# --- part_1: Exhaust_Valve_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(14.0, 0.0)
wp = wp.lineTo(4.0, 8.0)
wp = wp.threePointArc((3.25, 12.0), (3.0, 16.0))
wp = wp.lineTo(3.0, 87.0)
wp = wp.lineTo(1.8, 89.0)
wp = wp.lineTo(3.0, 91.0)
wp = wp.lineTo(3.0, 97.0)
wp = wp.lineTo(0.0, 97.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = wp

cq.exporters.export(result, 'valve_exhaust.step')