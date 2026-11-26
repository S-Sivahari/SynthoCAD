import cadquery as cq
import math

# --- part_1: Rim Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(216.0)
wp = wp.moveTo(0.0, 0.0).circle(212.0)
wp = wp.extrude(190.0)
result = wp

# --- part_2: Outer Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(222.0)
wp = wp.moveTo(0.0, 0.0).circle(212.0)
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Inner Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 176.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(222.0)
wp = wp.moveTo(0.0, 0.0).circle(212.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'wheel_rim_barrel.step')