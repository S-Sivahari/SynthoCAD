import cadquery as cq
import math

# --- part_1: End Cap Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.extrude(25.0)
result = wp

# --- part_2: Rod Seal Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(25.0)
result = result.cut(wp)

# --- part_3: Port Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 50.0, 12.5),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(15.0)
result = result.union(wp)

cq.exporters.export(result, 'hydraulic_end_cap.step')