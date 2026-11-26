import cadquery as cq
import math

# --- part_1: Crossbar Grip ---
wp = cq.Workplane('XY').transformed(
    offset=(-60.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(120.0)
result = wp

# --- part_2: Left Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(-60.0, -6.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Right Leg ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, -6.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_4: Left Mounting Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(-60.0, -6.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_5: Right Mounting Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, -6.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'pull_handle_u_shape.step')