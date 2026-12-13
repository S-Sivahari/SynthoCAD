import cadquery as cq
import math

# --- part_1: C-Channel Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(80.0, 0.0)
wp = wp.lineTo(80.0, 100.0)
wp = wp.lineTo(0.0, 100.0)
wp = wp.lineTo(0.0, 96.0)
wp = wp.lineTo(76.0, 96.0)
wp = wp.lineTo(76.0, 4.0)
wp = wp.lineTo(0.0, 4.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(2000.0)
result = wp

cq.exporters.export(result, 'chassis_rail_c_channel.step')