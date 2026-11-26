import cadquery as cq
import math

# --- part_1: Driven_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Cable_Connector_Tang ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'speedometer_driven_gear.step')