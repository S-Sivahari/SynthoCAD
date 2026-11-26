import cadquery as cq
import math

# --- part_1: Pump_Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(31.0)
wp = wp.extrude(22.0)
result = wp

cq.exporters.export(result, 'oil_pump_geronter.step')