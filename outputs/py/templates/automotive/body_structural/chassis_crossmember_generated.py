import cadquery as cq
import math

# --- part_1: Box Section Crossmember ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -40.0)
wp = wp.lineTo(30.0, -40.0)
wp = wp.lineTo(30.0, 40.0)
wp = wp.lineTo(-30.0, 40.0)
wp = wp.lineTo(-30.0, -40.0)
wp = wp.close()
wp = wp.moveTo(-27.0, -37.0)
wp = wp.lineTo(27.0, -37.0)
wp = wp.lineTo(27.0, 37.0)
wp = wp.lineTo(-27.0, 37.0)
wp = wp.lineTo(-27.0, -37.0)
wp = wp.close()
wp = wp.extrude(1200.0)
result = wp

cq.exporters.export(result, 'chassis_crossmember.step')