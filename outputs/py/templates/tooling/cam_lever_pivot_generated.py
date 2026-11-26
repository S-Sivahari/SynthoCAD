import cadquery as cq
import math

# --- part_1: Eccentric Cam Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(14.0)
result = wp

# --- part_2: Eccentric Shaft Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(6.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_3: Lever Handle ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, 7.0, 7.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(80.0)
result = result.union(wp)

cq.exporters.export(result, 'cam_lever_pivot.step')