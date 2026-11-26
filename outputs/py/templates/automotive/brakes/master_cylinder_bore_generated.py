import cadquery as cq
import math

# --- part_1: MC Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(160.0)
result = wp

# --- part_2: Piston Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(140.0)
result = result.cut(wp)

# --- part_3: Reservoir Boss 1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 20.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_4: Reservoir Boss 2 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 20.0, 100.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'master_cylinder_bore.step')