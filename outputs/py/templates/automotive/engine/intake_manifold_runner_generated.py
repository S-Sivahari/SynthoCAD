import cadquery as cq
import math

# --- part_1: Runner_Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(22.0)
wp = wp.extrude(200.0)
result = wp

cq.exporters.export(result, 'intake_manifold_runner.step')