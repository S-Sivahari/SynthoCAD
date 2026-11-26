import cadquery as cq
import math

# --- part_1: Injector_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.25)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Electrical_Connector_Block ---
wp = cq.Workplane('XY').transformed(
    offset=(-9.0, -7.25, 28.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(18.0, 0.0)
wp = wp.lineTo(18.0, 22.0)
wp = wp.lineTo(0.0, 22.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Injector_Tip ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -14.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.75)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'fuel_injector_body.step')