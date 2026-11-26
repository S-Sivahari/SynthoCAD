import cadquery as cq
import math

# --- part_1: Hex Body ---
wp = cq.Workplane('XY').transformed(
    offset=(-2.75, -2.75, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.75, -2.75)
wp = wp.lineTo(2.75, -2.75)
wp = wp.lineTo(2.75, 2.75)
wp = wp.lineTo(-2.75, 2.75)
wp = wp.lineTo(-2.75, -2.75)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Male Thread Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.5)
wp = wp.extrude(6.0)
result = result.union(wp)

# --- part_3: Female Thread Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 6.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.5)
wp = wp.extrude(6.0)
result = result.cut(wp)

cq.exporters.export(result, 'pcb_standoff.step')