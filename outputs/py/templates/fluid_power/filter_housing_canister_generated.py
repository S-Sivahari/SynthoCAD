import cadquery as cq
import math

# --- part_1: Canister Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(41.0)
wp = wp.extrude(150.0)
result = wp

# --- part_2: Top Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 148.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_3: Inlet/Outlet Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 148.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_4: Bottom Drain Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'filter_housing_canister.step')