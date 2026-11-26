import cadquery as cq
import math

# --- part_1: Rack_Bar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-50.0, -7.0)
wp = wp.lineTo(50.0, -7.0)
wp = wp.lineTo(50.0, 7.0)
wp = wp.lineTo(-50.0, 7.0)
wp = wp.lineTo(-50.0, -7.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

cq.exporters.export(result, 'rack_gear_straight.step')