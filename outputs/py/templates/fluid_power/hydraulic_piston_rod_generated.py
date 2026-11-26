import cadquery as cq
import math

# --- part_1: Rod Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(500.0)
result = wp

# --- part_2: Threaded End ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 500.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(22.5)
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_3: Piston Land ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(39.0)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'hydraulic_piston_rod.step')