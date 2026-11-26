import cadquery as cq
import math

# --- part_1: Pulley_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(16.0)
result = wp

# --- part_2: Bore_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(16.0)
result = result.cut(wp)

cq.exporters.export(result, 'timing_belt_pulley.step')