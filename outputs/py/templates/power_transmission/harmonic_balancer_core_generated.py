import cadquery as cq
import math

# --- part_1: Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(27.5)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(25.0)
result = wp

# --- part_2: Inertia_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(80.0)
wp = wp.moveTo(0.0, 0.0).circle(64.5)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'harmonic_balancer_core.step')