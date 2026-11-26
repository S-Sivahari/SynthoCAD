import cadquery as cq
import math

# --- part_1: Longitudinal Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(800.0)
result = wp

# --- part_2: Front Crossmember ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 300.0, 100.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(600.0)
result = result.union(wp)

# --- part_3: Rear Crossmember ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 300.0, 700.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(600.0)
result = result.union(wp)

# --- part_4: Corner Mount Pad ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, -20.0, -8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'subframe_cradle.step')