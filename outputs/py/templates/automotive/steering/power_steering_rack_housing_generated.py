import cadquery as cq
import math

# --- part_1: Rack Housing Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 300.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(600.0)
result = wp

# --- part_2: Pinion Housing Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(-35.0, -35.0, -27.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(35.0)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(55.0)
result = result.union(wp)

cq.exporters.export(result, 'power_steering_rack_housing.step')