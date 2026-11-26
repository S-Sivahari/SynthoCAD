import cadquery as cq
import math

# --- part_1: Torsion Bar Span ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 450.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(900.0)
result = wp

# --- part_2: Left End Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(200.0)
result = result.union(wp)

# --- part_3: Right End Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 900.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.extrude(200.0)
result = result.union(wp)

cq.exporters.export(result, 'sway_bar_torsion.step')