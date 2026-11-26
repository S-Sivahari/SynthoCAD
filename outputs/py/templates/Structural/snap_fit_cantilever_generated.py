import cadquery as cq
import math

# --- part_1: Cantilever Beam ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.0, -0.4)
wp = wp.lineTo(1.0, -0.4)
wp = wp.lineTo(1.0, 0.4)
wp = wp.lineTo(-1.0, 0.4)
wp = wp.lineTo(-1.0, -0.4)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Retention Hook ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.5, -0.75)
wp = wp.lineTo(2.5, -0.75)
wp = wp.lineTo(2.5, 0.75)
wp = wp.lineTo(-2.5, 0.75)
wp = wp.lineTo(-2.5, -0.75)
wp = wp.close()
wp = wp.extrude(1.2)
result = result.union(wp)

cq.exporters.export(result, 'snap_fit_cantilever.step')