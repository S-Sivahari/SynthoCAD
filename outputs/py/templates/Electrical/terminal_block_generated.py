import cadquery as cq
import math

# --- part_1: Terminal_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -5.0)
wp = wp.lineTo(10.0, -5.0)
wp = wp.lineTo(10.0, 5.0)
wp = wp.lineTo(-10.0, 5.0)
wp = wp.lineTo(-10.0, -5.0)
wp = wp.close()
wp = wp.extrude(15.0)
result = wp

# --- part_2: Wire_Hole_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(-5.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -12.0))
wp = wp.moveTo(0.0, 0.0).circle(1.5)
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_3: Wire_Hole_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(5.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -12.0))
wp = wp.moveTo(0.0, 0.0).circle(1.5)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'terminal_block.step')