import cadquery as cq
import math

# --- part_1: Retainer_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(5.0, 0.0)
wp = wp.lineTo(14.0, 0.0)
wp = wp.lineTo(14.0, 10.0)
wp = wp.lineTo(3.75, 10.0)
wp = wp.lineTo(5.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = wp

cq.exporters.export(result, 'valve_retainer.step')