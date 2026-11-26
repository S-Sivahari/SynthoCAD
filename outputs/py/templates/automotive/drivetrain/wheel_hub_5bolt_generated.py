import cadquery as cq
import math

# --- part_1: Flange_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(65.0)
wp = wp.moveTo(0.0, 0.0).circle(30.05)
wp = wp.extrude(16.0)
result = wp

# --- part_2: Hub_Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(32.5)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Stud_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(57.15, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.15)
wp = wp.extrude(16.0)
result = result.cut(wp)

cq.exporters.export(result, 'wheel_hub_5bolt.step')