import cadquery as cq
import math

# --- part_1: Valve Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Solenoid Coil Housing ---
wp = cq.Workplane('XY').transformed(
    offset=(-18.0, -18.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-18.0, -18.0)
wp = wp.lineTo(18.0, -18.0)
wp = wp.lineTo(18.0, 18.0)
wp = wp.lineTo(-18.0, 18.0)
wp = wp.lineTo(-18.0, -18.0)
wp = wp.close()
wp = wp.extrude(38.0)
result = result.union(wp)

# --- part_3: Inlet Port Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(16.0, 0.0, 20.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_4: Outlet Port Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, 0.0, 40.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'solenoid_valve_housing.step')