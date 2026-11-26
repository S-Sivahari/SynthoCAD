import cadquery as cq
import math

# --- part_1: Outer Metal Case Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Inner Seal Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Lip Cavity ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.75)
wp = wp.extrude(2.0)
result = result.cut(wp)

cq.exporters.export(result, 'oil_seal_lip.step')