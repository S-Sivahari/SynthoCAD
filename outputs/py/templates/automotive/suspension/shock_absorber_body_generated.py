import cadquery as cq
import math

# --- part_1: Shock Body Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(300.0)
result = wp

# --- part_2: Bottom Eye Mount ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_3: Eye Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(22.0)
result = result.cut(wp)

cq.exporters.export(result, 'shock_absorber_body.step')