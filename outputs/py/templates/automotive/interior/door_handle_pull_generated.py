import cadquery as cq
import math

# --- part_1: Lever Handle Bar ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(130.0)
result = wp

# --- part_2: Pivot Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(18.0)
result = result.union(wp)

# --- part_3: Pivot Pin Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(18.0)
result = result.cut(wp)

# --- part_4: Return Spring Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 130.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'door_handle_pull.step')