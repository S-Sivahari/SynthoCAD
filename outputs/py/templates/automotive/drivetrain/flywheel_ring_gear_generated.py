import cadquery as cq
import math

# --- part_1: Flywheel_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(160.0)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(28.0)
result = wp

# --- part_2: Starter_Ring_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 26.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(162.5)
wp = wp.moveTo(0.0, 0.0).circle(152.5)
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Crank_Bolt_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(28.0)
result = result.cut(wp)

cq.exporters.export(result, 'flywheel_ring_gear.step')