import cadquery as cq
import math

# --- part_1: Cooler Tube Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(180.0)
result = wp

# --- part_2: Inlet Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Outlet Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 180.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'egr_cooler_tube.step')