import cadquery as cq
import math

# --- part_1: Tapered Web ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -0.675)
wp = wp.lineTo(30.0, -0.675)
wp = wp.lineTo(30.0, 0.675)
wp = wp.lineTo(-30.0, 0.675)
wp = wp.lineTo(-30.0, -0.675)
wp = wp.close()
wp = wp.extrude(700.0)
result = wp

# --- part_2: Outer Weld Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -0.9)
wp = wp.lineTo(10.0, -0.9)
wp = wp.lineTo(10.0, 0.9)
wp = wp.lineTo(-10.0, 0.9)
wp = wp.lineTo(-10.0, -0.9)
wp = wp.close()
wp = wp.extrude(700.0)
result = result.union(wp)

cq.exporters.export(result, 'b_pillar_reinforcement.step')