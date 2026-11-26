import cadquery as cq
import math

# --- part_1: Housing_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(45.0)
result = wp

# --- part_2: Outlet_Pipe ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -35.0, 30.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_3: Thermostat_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(40.0)
result = result.cut(wp)

cq.exporters.export(result, 'thermostat_housing.step')