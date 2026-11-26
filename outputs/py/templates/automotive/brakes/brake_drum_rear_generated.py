import cadquery as cq
import math

# --- part_1: Drum Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(115.0)
wp = wp.moveTo(0.0, 0.0).circle(100.0)
wp = wp.extrude(60.0)
result = wp

# --- part_2: Hub Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.moveTo(0.0, 0.0).circle(29.0)
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'brake_drum_rear.step')