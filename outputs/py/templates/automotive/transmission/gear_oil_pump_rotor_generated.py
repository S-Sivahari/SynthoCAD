import cadquery as cq
import math

# --- part_1: Rotor_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(29.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(20.0)
result = wp

cq.exporters.export(result, 'gear_oil_pump_rotor.step')