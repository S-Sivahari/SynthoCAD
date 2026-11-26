import cadquery as cq
import math

# --- part_1: Top Cross Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 550.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.moveTo(0.0, 0.0).circle(10.5)
wp = wp.extrude(440.0)
result = wp

# --- part_2: Left Side Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.moveTo(0.0, 0.0).circle(10.5)
wp = wp.extrude(550.0)
result = result.union(wp)

# --- part_3: Right Side Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(440.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.moveTo(0.0, 0.0).circle(10.5)
wp = wp.extrude(550.0)
result = result.union(wp)

# --- part_4: Lumbar Cross Brace ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 220.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -12.5)
wp = wp.lineTo(1.5, -12.5)
wp = wp.lineTo(1.5, 12.5)
wp = wp.lineTo(-1.5, 12.5)
wp = wp.lineTo(-1.5, -12.5)
wp = wp.close()
wp = wp.extrude(440.0)
result = result.union(wp)

cq.exporters.export(result, 'seat_backrest_frame.step')