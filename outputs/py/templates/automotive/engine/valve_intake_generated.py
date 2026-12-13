import cadquery as cq
import math

# --- part_1: Intake_Valve_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(16.5, 0.0)
wp = wp.lineTo(5.0, 8.0)
wp = wp.threePointArc((3.5, 13.0), (3.0, 18.0))
wp = wp.lineTo(3.0, 85.0)
wp = wp.lineTo(1.8, 87.0)
wp = wp.lineTo(3.0, 89.0)
wp = wp.lineTo(3.0, 95.0)
wp = wp.lineTo(0.0, 95.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = wp

cq.exporters.export(result, 'valve_intake.step')