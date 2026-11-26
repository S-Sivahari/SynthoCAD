import cadquery as cq
import math

# --- part_1: Flange_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(14.0)
result = wp

# --- part_2: Spigot ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 14.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Bolt_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(40.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'output_companion_flange.step')