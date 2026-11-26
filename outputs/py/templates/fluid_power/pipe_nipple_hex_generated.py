import cadquery as cq
import math

# --- part_1: Hex Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-12.0, -12.0)
wp = wp.lineTo(12.0, -12.0)
wp = wp.lineTo(12.0, 12.0)
wp = wp.lineTo(-12.0, 12.0)
wp = wp.lineTo(-12.0, -12.0)
wp = wp.close()
wp = wp.extrude(18.0)
result = wp

# --- part_2: Thread A ---
wp = cq.Workplane('XY').transformed(
    offset=(-10.65, -10.65, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.65)
wp = wp.extrude(16.0)
result = result.union(wp)

# --- part_3: Thread B ---
wp = cq.Workplane('XY').transformed(
    offset=(-10.65, -10.65, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.65)
wp = wp.extrude(16.0)
result = result.union(wp)

# --- part_4: Through Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(-7.5, -7.5, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.5)
wp = wp.extrude(50.0)
result = result.cut(wp)

cq.exporters.export(result, 'pipe_nipple_hex.step')