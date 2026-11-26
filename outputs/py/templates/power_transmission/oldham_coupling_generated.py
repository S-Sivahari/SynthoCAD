import cadquery as cq
import math

# --- part_1: Driver_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Center_Float_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Driven_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'oldham_coupling.step')