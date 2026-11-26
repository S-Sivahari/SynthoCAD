import cadquery as cq
import math

# --- part_1: Lens Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-140.0, -60.0)
wp = wp.lineTo(140.0, -60.0)
wp = wp.lineTo(140.0, 60.0)
wp = wp.lineTo(-140.0, 60.0)
wp = wp.lineTo(-140.0, -60.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Side Walls ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-140.0, -60.0)
wp = wp.lineTo(140.0, -60.0)
wp = wp.lineTo(140.0, 60.0)
wp = wp.lineTo(-140.0, 60.0)
wp = wp.lineTo(-140.0, -60.0)
wp = wp.close()
wp = wp.moveTo(-137.0, -57.0)
wp = wp.lineTo(137.0, -57.0)
wp = wp.lineTo(137.0, 57.0)
wp = wp.lineTo(-137.0, 57.0)
wp = wp.lineTo(-137.0, -57.0)
wp = wp.close()
wp = wp.extrude(80.0)
result = result.union(wp)

cq.exporters.export(result, 'headlight_lens_shell.step')